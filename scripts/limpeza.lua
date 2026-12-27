-- Aurora Gazette · Copyright (c) 2026 Bru Z. · https://github.com/bru-z/aurora-gazette
-- SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
--
-- Filtro do pandoc: do texto das notícias, só passa o que é texto, link e imagem.
-- Código HTML, atributos e links que não abrem uma página (javascript:, data:...) ficam de fora,
-- no Kindle, no e-mail e no site.
-- Pandoc filter: only text, links and images get through from the news. HTML code, attributes and
-- links that don't open a page (javascript:, data:...) are left out of the Kindle, email and site.

local PERMITIDOS = { http = true, https = true, mailto = true }

local function seguro(endereco)
  local limpo = endereco:gsub('[%c%s]', '')
  local esquema = limpo:match('^(%a[%w+.-]*):')
  return esquema == nil or PERMITIDOS[esquema:lower()] == true
end

local function sem_atributos(el)
  el.attributes = {}
  return el
end

function Link(el)
  if not seguro(el.target) then return el.content end
  return sem_atributos(el)
end

function Image(el)
  if not seguro(el.src) then return {} end
  return sem_atributos(el)
end

function RawInline(el)
  if el.format:match('^html') and el.text:lower():match('^<br%s*/?>$') then
    return pandoc.LineBreak()
  end
  return {}
end

function RawBlock() return {} end

Header, Div, Span, Code, CodeBlock =
  sem_atributos, sem_atributos, sem_atributos, sem_atributos, sem_atributos
