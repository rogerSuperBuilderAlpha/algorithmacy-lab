-- For a one-sheet document: removes the page break take_homes.lua puts before the
-- first heading, so the sheet does not open on a blank page. No course text here.
function Pandoc(doc)
  local b = doc.blocks[1]
  if b and b.t == 'RawBlock' and b.format == 'openxml' and b.text:find('w:type="page"') then
    doc.blocks:remove(1)
  end
  return doc
end
