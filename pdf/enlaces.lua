-- Convierte los enlaces internos (a otros .md del repo) en texto plano,
-- porque dentro del PDF no apuntan a nada. Los enlaces web se mantienen.
function Link(el)
  if el.target:match("^https?://") then
    return el
  end
  return el.content
end
