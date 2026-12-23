return { "nvim-neo-tree/neo-tree.nvim",                    -- file explorer
  branch = "v3.x",
  dependencies = {
    "nvim-lua/plenary.nvim",
    "nvim-tree/nvim-web-devicons",
  }, 
  config = function() 
    require("neo-tree").setup( {
      close_if_last_window = false, -- Close Neo-tree if it is the last window left in the tab
      popup_border_style = "rounded",
      enable_git_status = true,
      enable_diagnostics = true,
      open_files_do_not_replace_types = { "terminal", "trouble", "qf" }, -- when opening files, do not use windows containing these filetypes or buftypes
      sort_case_insensitive = false, -- used when sorting files and directories in the tree
      sort_function = nil , -- use a custom function for sorting files and directories in the tree 
      -- sort_function = function (a,b)
      --       if a.type == b.type then
      --           return a.path > b.path
      --       else
      --           return a.type > b.type
      --       end
      --   end , -- this sorts files and directories descendantly
      default_component_configs = {
        container = {
          enable_character_fade = true
        },
        indent = {
          indent_size = 1,
          padding = 1, -- extra padding on left hand side
          -- indent guides
          with_markers = true,
          indent_marker = "│",
          last_indent_marker = "└",
          highlight = "NeoTreeIndentMarker",
          -- expander config, needed for nesting files
          with_expanders = nil, -- if nil and file nesting is enabled, will enable expanders
          expander_collapsed = "",
          expander_expanded = "",
          expander_highlight = "NeoTreeExpander",
        },
        icon = {
          folder_closed = "",
          folder_open = "",
          folder_empty = "󰜌",
          -- The next two settings are only a fallback, if you use nvim-web-devicons and configure default icons there
          -- then these will never be used.
          default = "*",
          highlight = "NeoTreeFileIcon"
        },
        modified = {
          symbol = "[+]",
          highlight = "NeoTreeModified",
        },
        name = {
          trailing_slash = false,
          use_git_status_colors = true,
          highlight = "NeoTreeFileName",
        },
        git_status = {
          symbols = {
            -- Change type
            added     = "", -- or "✚", but this is redundant info if you use git_status_colors on the name
            modified  = "", -- or "", but this is redundant info if you use git_status_colors on the name
            deleted   = "✖",-- this can only be used in the git_status source
            renamed   = "󰁕",-- this can only be used in the git_status source
            -- Status type
            untracked = "",
            ignored   = "",
            unstaged  = "󰄱",
            staged    = "",
            conflict  = "",
          }
        },
        -- If you don't want to use these columns, you can set `enabled = false` for each of them individually
        file_size = {
          enabled = true,
          required_width = 64, -- min width of window required to show this column
        },
        type = {
          enabled = true,
          required_width = 122, -- min width of window required to show this column
        },
        last_modified = {
          enabled = true,
          required_width = 88, -- min width of window required to show this column
        },
        created = {
          enabled = true,
          required_width = 110, -- min width of window required to show this column
        },
        symlink_target = {
          enabled = true,
        },
      },
      -- A list of functions, each representing a global custom command
      -- that will be available in all sources (if not overridden in `opts[source_name].commands`)
      -- see `:h neo-tree-custom-commands-global`
      commands = {},
      window = {
        position = "left",
        width = 30,
        mapping_options = {
          noremap = true,
          nowait = true,
        },
      }, 

      filesystem = {
        filtered_items = {
          visible = false, -- when true, they will just be displayed differently than normal items
          hide_dotfiles = false,
          hide_gitignored = false,
          hide_hidden = false, -- only works on Windows for hidden files/directories
          hide_by_name = {
            --"node_modules"
          },
          hide_by_pattern = { -- uses glob style patterns
            "*.aux",
            "*.fdb_latexmk",
            "*.fls",
            "paper.log",
            "*.synctex.gz",
            "*.synctex.toc",
            "*.toc",
            "*.class",
            -- "*.out",
            --"*.meta",
            --"*/src/*/tsconfig.json",
          },
          always_show = { -- remains visible even if other settings would normally hide it
            ".gitignore",
          },
          never_show = { -- remains hidden even if visible is toggled to true, this overrides always_show
            ".DS_Store",
            "__pycache__"
          },
          never_show_by_pattern = { -- uses glob style patterns
            --".null-ls_*",
          },
        },
        follow_current_file = {
          enabled = false, -- This will find and focus the file in the active buffer every time
          --               -- the current file is changed while the tree is open.
          leave_dirs_open = false, -- `false` closes auto expanded dirs, such as with `:Neotree reveal`
        },
        group_empty_dirs = false, -- when true, empty folders will be grouped together
        hijack_netrw_behavior = "open_default", -- netrw disabled, opening a directory opens neo-tree
                                                -- in whatever position is specified in window.position
                              -- "open_current",  -- netrw disabled, opening a directory opens within the
                                                -- window like netrw would, regardless of window.position
                              -- "disabled",    -- netrw left alone, neo-tree does not handle opening dirs
        use_libuv_file_watcher = false, -- This will use the OS level file watchers to detect changes
                                        -- instead of relying on nvim autocmd events.
        window = {
          mappings = {
            -- ["."] = "set_root",
            -- ["oh"] = "toggle_hidden",
            -- ["/"] = "fuzzy_finder",
            -- ["D"] = "fuzzy_finder_directory",
            -- ["#"] = "fuzzy_sorter", -- fuzzy sorting using the fzy algorithm
            -- ["D"] = "fuzzy_sorter_directory",
            -- ["f"] = "filter_on_submit",
            -- ["<c-x>"] = "clear_filter",
            -- ["[g"] = "prev_git_modified",
            -- ["]g"] = "next_git_modified",
            -- ["o"] = { "show_help", nowait=false, config = { title = "Order by", prefix_key = "o" }},
            -- ["oc"] = { "order_by_created", nowait = false },
            -- ["od"] = { "order_by_diagnostics", nowait = false },
            -- ["og"] = { "order_by_git_status", nowait = false },
            -- ["om"] = { "order_by_modified", nowait = false },
            -- ["on"] = { "order_by_name", nowait = false },
            -- ["os"] = { "order_by_size", nowait = false },
            -- ["ot"] = { "order_by_type", nowait = false },
            ["H"] = "navigate_up",
            ["L"] = "set_root",
						["Y"] = function(state)
							local node = state.tree:get_node()
							local path = vim.fn.fnamemodify(node:get_id(), ":.")

							require("osc52").copy(path)
							vim.notify("Copied: " .. path)
						end,
						["O"] = function(state)
							local node = state.tree:get_node()
							local path = node:get_id()
							local extension = vim.fn.fnamemodify(path, ":e"):lower()

							local image_extensions = {
								png = true,
								jpg = true,
								jpeg = true,
								gif = true,
								webp = true,
								tif = true,
								tiff = true,
								bmp = true,
								heic = true,
							}

							if extension == "pdf" or image_extensions[extension] then
								local app = extension == "pdf" and "Skim" or "Preview"
								vim.fn.jobstart({ "open", "-a", app, path }, { detach = true })
							else
								require("neo-tree.canvas").dispatch("open", state)
							end
						end,
          },
          fuzzy_finder_mappings = { -- define keymaps for filter popup window in fuzzy_finder_mode
            -- ["<down>"] = "move_cursor_down",
            -- ["<C-n>"] = "move_cursor_down",
            -- ["<up>"] = "move_cursor_up",
            -- ["<C-p>"] = "move_cursor_up",
            -- ['<key>'] = function(state, scroll_padding) ... end,
          },
        },

        commands = {}, -- Add a custom command or override a global one using the same function name
        filesystem = {
          async_directory_scan = "auto", -- Can help with large directories
          use_libuv_file_watcher = true, -- More efficient file watching
        }
      },
    })

    local opts = { noremap = true, silent = true }
    local keymap = vim.api.nvim_set_keymap
    keymap("n", "<leader>e", ":Neotree toggle<cr>", opts)
    keymap("n", "<leader>u", ":UndotreeToggle<cr>", opts)


    local events = require("neo-tree.events")

    local function handleTreeEvent()
      local dapui = require("dapui")

      -- Check if any dapui windows are open
      local dapui_open = false
      for _, win in ipairs(vim.api.nvim_list_wins()) do
        local buf = vim.api.nvim_win_get_buf(win)
        local ft = vim.bo[buf].filetype
        if ft and ft:match('^dapui_') then
          dapui_open = true
          break
        end
      end

      if dapui_open then
        dapui.open({ reset = true })
      end
    end

    events.subscribe({
        event = events.NEO_TREE_WINDOW_AFTER_CLOSE,
        handler = handleTreeEvent,
    })
  end
}
