-- DOCX konspektów w systemie wizualnym Ponad Murami (EPUB → pandoc → DOCX).
-- Nadaje akapitom style z szablonu (scripts/docx_pm.py reference): uwagi, ostrzeżenia,
-- podpisy cytatów i tagi; na okładce zamiast daty ISO – miesiąc budowania.

local MONTHS = {
  pl = {'Styczeń', 'Luty', 'Marzec', 'Kwiecień', 'Maj', 'Czerwiec', 'Lipiec', 'Sierpień', 'Wrzesień',
        'Październik', 'Listopad', 'Grudzień'},
  en = {'January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October',
        'November', 'December'},
  es = {'Enero', 'Febrero', 'Marzo', 'Abril', 'Mayo', 'Junio', 'Julio', 'Agosto', 'Septiembre', 'Octubre',
        'Noviembre', 'Diciembre'},
  pt = {'Janeiro', 'Fevereiro', 'Março', 'Abril', 'Maio', 'Junho', 'Julho', 'Agosto', 'Setembro', 'Outubro',
        'Novembro', 'Dezembro'},
  fr = {'Janvier', 'Février', 'Mars', 'Avril', 'Mai', 'Juin', 'Juillet', 'Août', 'Septembre', 'Octobre',
        'Novembre', 'Décembre'},
}

local LOUD = {warning = true, important = true, danger = true, caution = true, attention = true, error = true}

local function styled(style, blocks)
  return pandoc.Div(blocks, pandoc.Attr('', {}, {['custom-style'] = style}))
end

function Meta(meta)
  local lang = pandoc.utils.stringify(meta.lang or meta.language or 'pl'):sub(1, 2):lower()
  local names = MONTHS[lang] or MONTHS.pl
  meta.date = names[tonumber(os.date('%m'))] .. ' ' .. os.date('%Y')
  return meta
end

-- uwagi dla animatora: pole w kolorze papieru, etykieta zamiast nagłówka
function Div(div)
  if not div.classes:includes('admonition') then return nil end
  local loud = false
  for _, c in ipairs(div.classes) do if LOUD[c] then loud = true end end
  local box = loud and 'PM Warning' or 'PM Note'
  local blocks = div.content
  if #blocks > 0 and (blocks[1].t == 'Para' or blocks[1].t == 'Plain') then
    blocks[1] = styled(box .. ' Label', {blocks[1]})
  end
  return styled(box, blocks)
end

-- podpis cytatu („—Jan Paweł II”) jako etykieta pod cytatem
local function mark_attribution(blocks)
  local last = blocks[#blocks]
  if not last then return end
  if last.t == 'Div' then return mark_attribution(last.content) end
  if last.t == 'Para' and #last.content > 0 and last.content[1].t == 'Str'
      and last.content[1].text:sub(1, 3) == '—' then
    blocks[#blocks] = styled('PM Attribution', {last})
  end
end

function BlockQuote(quote)
  mark_attribution(quote.content)
  return quote
end

-- tagi: „Tagi:” jako etykieta, każdy tag w polu, bez przecinków i linków
local function has_badge(inline)
  if inline.classes and inline.classes:includes('sd-badge') then return true end
  local found = false
  pandoc.walk_inline(inline, {Span = function(s) if s.classes:includes('sd-badge') then found = true end end})
  return found
end

function Para(para)
  local intro, tags, seen = {}, {}, false
  for _, inline in ipairs(para.content) do
    if (inline.t == 'Span' or inline.t == 'Link') and has_badge(inline) then
      seen = true
      local text = pandoc.utils.stringify(inline)
      table.insert(tags, pandoc.Span({pandoc.Str('\u{00A0}' .. text .. '\u{00A0}')}, pandoc.Attr('', {}, {['custom-style'] = 'PM Tag'})))
      table.insert(tags, pandoc.Str(' '))
    elseif not seen then
      table.insert(intro, inline)
    end
  end
  if not seen then return nil end
  local label = pandoc.utils.stringify(intro):gsub('%s+$', '')
  local content = {pandoc.Span({pandoc.Str(label)}, pandoc.Attr('', {}, {['custom-style'] = 'PM Tags Label'})), pandoc.Str(' ')}
  for _, t in ipairs(tags) do table.insert(content, t) end
  return styled('PM Tags', {pandoc.Para(content)})
end
