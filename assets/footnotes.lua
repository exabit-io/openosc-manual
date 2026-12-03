-- Print build only. Pandoc collects notes at the end of the document; a printed page wants them at its
-- foot. Each note becomes an inline span.footnote, which manual.css floats there (float: footnote).
function Note(note)
  local inlines = pandoc.utils.blocks_to_inlines(note.content, {pandoc.LineBreak()})
  return pandoc.Span(inlines, pandoc.Attr("", {"footnote"}))
end
