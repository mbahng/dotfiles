#!/usr/bin/env bash
# Claude Code status line. Reads the session JSON on stdin (schema: https://code.claude.com/docs/en/statusline).
# Layout: model@effort-style │ session name │ cwd │ ctx bar used/size      (right-aligned) 5h bar % reset │ 7d bar % reset │ email
export LC_ALL=en_US.UTF-8

input=$(cat)

IFS=$'\x1f' read -r model effort style session cwd ctx_used ctx_size h5_pct h5_reset d7_pct d7_reset < <(
  jq -r '[
    (.model.id // .model.display_name // "?"),
    (.effort.level // ""),
    (.output_style.name // ""),
    (.session_name // ""),
    (.workspace.current_dir // .cwd // ""),
    (.context_window.total_input_tokens // 0),
    (.context_window.context_window_size // 0),
    (.rate_limits.five_hour.used_percentage // ""),
    (.rate_limits.five_hour.resets_at // ""),
    (.rate_limits.seven_day.used_percentage // ""),
    (.rate_limits.seven_day.resets_at // "")
  ] | map(tostring) | join("\u001f")' <<<"$input"
)

email=$(jq -r '.oauthAccount.emailAddress // empty' ~/.claude.json 2>/dev/null)

# Colors (256-color): orange accent, dim gray text, dark text on badges.
ORANGE=$'\e[38;5;209m'
DIM=$'\e[38;5;244m'
FAINT=$'\e[38;5;238m'
TEXT=$'\e[38;5;250m'
BADGE=$'\e[48;5;209m\e[38;5;235m'
CWDBG=$'\e[48;5;52m\e[38;5;209m'
RST=$'\e[0m'
SEP="${FAINT} │ ${RST}"

# claude-opus-5-6 -> opus5.6 ; claude-sonnet-5 -> sonnet5
short_model() {
  local m=${1#claude-}
  if [[ $m =~ ^([a-z]+)-([0-9]+)(-([0-9]+))?(-[0-9]{8})?$ ]]; then
    m="${BASH_REMATCH[1]}${BASH_REMATCH[2]}${BASH_REMATCH[4]:+.${BASH_REMATCH[4]}}"
  fi
  printf '%s' "$m"
}

# bar <percent 0-100> <width>: filled orange line, a marker at the fill point, faint remainder.
bar() {
  local pct=${1%.*} width=$2 pos i out=""
  ((pct < 0)) && pct=0
  ((pct > 100)) && pct=100
  pos=$((pct * (width - 1) / 100))
  for ((i = 0; i < width; i++)); do
    if ((i < pos)); then out+="${ORANGE}─"
    elif ((i == pos)); then out+="${TEXT}┃"
    else out+="${FAINT}─"
    fi
  done
  printf '%s%s' "$out" "$RST"
}

# Token count -> 119k / 1.2M
human() {
  local n=$1
  if ((n >= 1000000)); then printf '%d.%dM' $((n / 1000000)) $((n % 1000000 / 100000))
  elif ((n >= 1000)); then printf '%dk' $((n / 1000))
  else printf '%d' "$n"
  fi
}

# Seconds until epoch -> 21m / 3h5m / 2d14h
until_reset() {
  local s=$(($1 - $(date +%s)))
  ((s < 0)) && s=0
  local d=$((s / 86400)) h=$((s % 86400 / 3600)) m=$((s % 3600 / 60))
  if ((d > 0)); then printf '%dd%dh' "$d" "$h"
  elif ((h > 0)); then printf '%dh%dm' "$h" "$m"
  else printf '%dm' "$m"
  fi
}

# --- left side ---
tag=$(short_model "$model")
suffix=""
[[ -n $effort ]] && suffix="$effort"
[[ -n $style ]] && suffix="${suffix:+$suffix-}$style"
left="${ORANGE}${tag}${DIM}${suffix:+@$suffix}${RST}"

[[ -n $session ]] && left+="${SEP}${BADGE} ${session} ${RST}"

if [[ -n $cwd ]]; then
  left+="${SEP}${CWDBG} ${cwd/#$HOME/~} ${RST}"
fi

if ((ctx_size > 0)); then
  ctx_pct=$((ctx_used * 100 / ctx_size))
  left+="${SEP}${TEXT}ctx ${RST}$(bar "$ctx_pct" 12) ${TEXT}$(human "$ctx_used")/$(human "$ctx_size")${RST}"
fi

# --- right side ---
right=""
add_right() { right+="${right:+$SEP}$1"; }
if [[ -n $h5_pct ]]; then
  add_right "${TEXT}5h ${RST}$(bar "$h5_pct" 12) ${TEXT}${h5_pct%.*}% $(until_reset "$h5_reset")${RST}"
fi
if [[ -n $d7_pct ]]; then
  add_right "${TEXT}7d ${RST}$(bar "$d7_pct" 12) ${TEXT}${d7_pct%.*}% $(until_reset "$d7_reset")${RST}"
fi
[[ -n $email ]] && add_right "${DIM}${email}${RST}"

# --- join, right-aligning when the terminal is wide enough ---
visible_len() {
  local plain
  plain=$(printf '%s' "$1" | sed $'s/\e\\[[0-9;]*m//g')
  printf '%d' "${#plain}"
}

if [[ -z $right ]]; then
  printf '%s\n' "$left"
  exit 0
fi

cols=${COLUMNS:-0}
# Claude Code draws the line inside its own margins; keep a few columns spare.
avail=$((cols - 6))
gap=$((avail - $(visible_len "$left") - $(visible_len "$right")))
if ((cols > 0 && gap >= 2)); then
  printf '%s%*s%s\n' "$left" "$gap" "" "$right"
else
  printf '%s\n%s\n' "$left" "$right"
fi
