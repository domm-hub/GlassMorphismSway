-- Add this at the end of your init.lua
local highlight_groups = {
    "Normal", "NormalNC", "Comment", "Constant", "Special", "Identifier",
    "Statement", "PreProc", "Type", "Underlined", "Todo", "String",
    "Function", "Conditional", "Repeat", "Operator", "Structure",
    "LineNr", "NonText", "SignColumn", "CursorLine", "CursorLineNr",
    "StatusLine", "StatusLineNC", "EndOfBuffer",
}

for _, group in ipairs(highlight_groups) do
    vim.api.nvim_set_hl(0, group, { bg = "none", ctermbg = "none" })
end
