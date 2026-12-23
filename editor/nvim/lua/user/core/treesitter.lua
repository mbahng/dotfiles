-- nvim-treesitter `main` branch (the old `master` branch is frozen and breaks on Neovim >= 0.12).
-- `main` only installs parsers/queries; highlighting is started per buffer with vim.treesitter.start().
-- Requires tree-sitter-cli, tar, curl, and a C compiler.
local parsers = {
  "python",
  "c",
  "cpp",
  "java",
  "lua",
  "bash",
  "systemverilog", -- `verilog` on the old master branch
  "html",
  "css",
  "markdown_inline",
  "markdown",
  "javascript",
  "jsdoc",
  "typescript",
  "json",
  "yaml",
  "latex",
  "asm",
  "nasm",
}

-- Start treesitter highlighting in a buffer if a parser for its filetype is installed.
-- Also keeps regex `syntax` on (the old `additional_vim_regex_highlighting = true`).
local function start(buf)
  if pcall(vim.treesitter.start, buf) then
    vim.bo[buf].syntax = "on"
    return true
  end
  return false
end

return {
  "nvim-treesitter/nvim-treesitter",
  branch = "main",
  lazy = false, -- main does not support lazy-loading
  build = ":TSUpdate",

  config = function()
    require("nvim-treesitter").install(parsers)

    vim.api.nvim_create_autocmd("FileType", {
      group = vim.api.nvim_create_augroup("user_treesitter", { clear = true }),
      callback = function(args)
        start(args.buf)
      end,
    })

    vim.keymap.set("n", "<C-p>", function()
      local buf = vim.api.nvim_get_current_buf()
      if vim.treesitter.highlighter.active[buf] then
        vim.treesitter.stop(buf)
        vim.notify("Treesitter highlight off")
      elseif start(buf) then
        vim.notify("Treesitter highlight on")
      else
        vim.notify("No treesitter parser for " .. vim.bo[buf].filetype, vim.log.levels.WARN)
      end
    end, { desc = "Toggle Treesitter highlight" })
  end,
}
