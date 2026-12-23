#!/bin/bash
# Fully quit Spokenly, including the WebKit renderers and the local
# transcription-worker process that holds the GGUF model in VRAM. Spokenly's
# main process, its crash monitor, and its workers all share one process
# group, so signaling the group (not just the "spokenly"-named processes)
# is what actually frees the GPU memory.
pid=$(pgrep -x spokenly | head -1)
[ -z "$pid" ] && exit 0
pgid=$(ps -o pgid= -p "$pid" | tr -d ' ')
[ -n "$pgid" ] && kill -TERM -- -"$pgid"
