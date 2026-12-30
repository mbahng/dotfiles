return { "toppair/peek.nvim",
  event = "VeryLazy",
  build = "deno task --quiet build:fast",
  config = function()
    require('peek').setup({
      auto_load = true,         -- whether to automatically load preview when
                                -- entering another markdown buffer
      close_on_bdelete = true,  -- close preview window on buffer delete

      syntax = true,            -- enable syntax highlighting, affects performance

      theme = 'light',           -- 'dark' or 'light'

      update_on_change = true,

      -- arch: open the preview in a new Brave window on the current screen.
      -- On Linux peek runs this command directly, and Brave (Chromium)
      -- honours --new-window even when it is already running. Not peek's
      -- webview: it needs GTK, which peek already has a workaround for.
      app = { 'brave', '--new-window' }, -- 'webview', 'browser', string or a table of strings
                                -- explained below

      filetype = { 'markdown' },-- list of filetypes to recognize as markdown

      -- relevant if update_on_change is true
      throttle_at = 200000,     -- start throttling when file exceeds this
                                -- amount of bytes in size
      throttle_time = 'auto',   -- minimum amount of time in milliseconds
                                -- that has to pass before starting new render
    })
    -- Don't scroll the preview to follow the cursor. peek has no option for
    -- this: every open (including auto_load's on BufEnter) calls app.init,
    -- which redefines app.scroll, then scrolls on open and on every
    -- CursorMoved/CursorMovedI. Stub app.scroll after each init instead.
    -- The preview still scrolls with its own keys (j/k/u/d/g/G).
    local app = require("peek.app")
    local init = app.init
    app.init = function(...)
      init(...)
      app.scroll = function() end
    end

    vim.api.nvim_create_user_command("PeekOpen", require("peek").open, {})
    vim.api.nvim_create_user_command("PeekClose", require("peek").close, {})

    -- Peek renders the buffer, not the file, and Neovim only notices an external
    -- write (e.g. by Claude Code) on focus or shell events. Watch each markdown
    -- file and reload it on change; the reload fires TextChanged, which peek's
    -- update_on_change already re-renders on.
    local uv = vim.uv or vim.loop
    local watchers = {}

    local function unwatch(buf)
      if watchers[buf] then
        watchers[buf]:stop()
        watchers[buf]:close()
        watchers[buf] = nil
      end
    end

    local function watch(buf)
      unwatch(buf)
      local path = vim.api.nvim_buf_get_name(buf)
      if path == "" or not uv.fs_stat(path) then return end
      local w = uv.new_fs_event()
      watchers[buf] = w
      w:start(path, {}, function()
        -- Debounce: a writer may truncate before writing, and reloading in
        -- between would show an empty file.
        w:stop()
        vim.defer_fn(function()
          if not vim.api.nvim_buf_is_valid(buf) then return unwatch(buf) end
          -- Atomic saves replace the inode and end the watch, so re-arm each time.
          watch(buf)
          if vim.fn.mode() ~= "c" then
            vim.cmd("checktime " .. buf)
          end
        end, 100)
      end)
    end

    local group = vim.api.nvim_create_augroup("PeekAutoReload", { clear = true })
    vim.api.nvim_create_autocmd({ "BufReadPost", "BufWritePost" }, {
      group = group,
      pattern = { "*.md", "*.markdown" },
      callback = function(args) watch(args.buf) end,
    })
    vim.api.nvim_create_autocmd({ "BufDelete", "BufWipeout" }, {
      group = group,
      callback = function(args) unwatch(args.buf) end,
    })
    -- peek loads VeryLazy, after any markdown buffer opened at startup was read.
    for _, buf in ipairs(vim.api.nvim_list_bufs()) do
      local name = vim.api.nvim_buf_get_name(buf)
      if vim.api.nvim_buf_is_loaded(buf) and (name:match("%.md$") or name:match("%.markdown$")) then
        watch(buf)
      end
    end
  end,
}

