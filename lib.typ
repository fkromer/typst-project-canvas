// project-canvas — a Typst template for a Project Canvas.
//
// The layout follows the OTF Project Canvas (SPEC RS-3, RL-4): a header
// band with title and metadata, and a four-column grid (two wide outer and
// two narrow inner columns) with region accent colors.

/// Accent colors of the OTF Project Canvas (SPEC RL-4).
#let canvas-colors = (
  orange: rgb("#ed7326"),
  yellow: rgb("#ffdf41"),
  blue: rgb("#31afe5"),
  green: rgb("#c6d76c"),
  purple: rgb("#956095"),
  pink: rgb("#e9609a"),
  gray: rgb("#6f6f6e"),
)

/// Font set: the freely licensed handwriting typeface Kalam (SIL OFL,
/// bundled in `fonts/`, see fonts/LICENSE-Kalam.txt) as stand-in for the
/// "Instant" family used in the RS-3 PDF, with a serif fallback (RL-4).
#let canvas-fonts = ("Kalam", "Libertinus Serif")

/// Standard field keys of the OTF Project Canvas (SPEC RS-3, RD-6).
#let otf-field-keys = (
  "purpose",
  "budget",
  "team",
  "environment",
  "milestones",
  "quality",
  "result",
  "customer",
  "resources",
  "risks-opportunities",
  "time",
)

/// Localized canvas titles, captions of the standard fields (SPEC RS-3,
/// RD-6) and metadata labels, extracted from the downloadable PDFs at
/// overthefence.com.de/project-canvas. Captions that could not be
/// machine-extracted (image-based PDF regions: nl "TIJD", vi "NGÂN SÁCH")
/// and the metadata labels are best-effort translations.
#let otf-locales = (
  en: (
    title: "The Project Canvas",
    meta-labels: (
      "created-by": "Created by",
      "created-where": "Created where",
      "created-when": "Created when",
    ),
    captions: (
      purpose: "Purpose",
      budget: "Budget",
      team: "Team",
      environment: "Environs",
      milestones: "Waypoints",
      quality: "Quality",
      result: "Result",
      customer: "Customer",
      resources: "Resources",
      risks-opportunities: "Risks + Chances",
      time: "Time",
    ),
  ),
  de: (
    title: "Project Canvas",
    meta-labels: (
      "created-by": "Erstellt von",
      "created-where": "Erstellt wo",
      "created-when": "Erstellt wann",
    ),
    captions: (
      purpose: "Zweck",
      budget: "Budget",
      team: "Team",
      environment: "Umfeld",
      milestones: "Etappenziele",
      quality: "Qualität",
      result: "Ergebnis",
      customer: "Kund:in",
      resources: "Ressourcen",
      risks-opportunities: "Risiken + Chancen",
      time: "Zeit",
    ),
  ),
  es: (
    title: "El Project Canvas",
    meta-labels: (
      "created-by": "Creado por",
      "created-where": "Creado donde",
      "created-when": "Creado cuando",
    ),
    captions: (
      purpose: "Propósito",
      budget: "Presupuesto",
      team: "Equipo",
      environment: "Condiciones",
      milestones: "Hitos",
      quality: "Calidad",
      result: "Resultado",
      customer: "Cliente",
      resources: "Recursos",
      risks-opportunities: "Oportunidades + Riesgos",
      time: "Tiempo",
    ),
  ),
  fr: (
    title: "Le Canevas de Projet",
    meta-labels: (
      "created-by": "Créé par",
      "created-where": "Créé où",
      "created-when": "Créé quand",
    ),
    captions: (
      purpose: "But",
      budget: "Budget",
      team: "Équipe",
      environment: "Conditions",
      milestones: "Jalons",
      quality: "Qualité",
      result: "Résultat",
      customer: "Client",
      resources: "Ressources",
      risks-opportunities: "Risques + Chances",
      time: "Temps",
    ),
  ),
  nl: (
    title: "Het Project Canvas",
    meta-labels: (
      "created-by": "Gemaakt door",
      "created-where": "Gemaakt waar",
      "created-when": "Gemaakt wanneer",
    ),
    captions: (
      purpose: "Doel",
      budget: "Budget",
      team: "Team",
      environment: "Condities",
      milestones: "Mijlpalen",
      quality: "Kwaliteit",
      result: "Resultaat",
      customer: "Klant",
      resources: "Middelen",
      risks-opportunities: "Risico's + Kansen",
      time: "Tijd",
    ),
  ),
  cs: (
    title: "Project Canvas",
    meta-labels: (
      "created-by": "Vytvořil",
      "created-where": "Vytvořeno kde",
      "created-when": "Vytvořeno kdy",
    ),
    captions: (
      purpose: "Účel",
      budget: "Rozpočet",
      team: "Tým",
      environment: "Podmínky",
      milestones: "Milníky",
      quality: "Kvalita",
      result: "Výsledek",
      customer: "Zákazník",
      resources: "Zdroje",
      risks-opportunities: "Rizika + Příležitosti",
      time: "Čas",
    ),
  ),
  sk: (
    title: "Project Canvas",
    meta-labels: (
      "created-by": "Vytvoril",
      "created-where": "Vytvorené kde",
      "created-when": "Vytvorené kedy",
    ),
    captions: (
      purpose: "Účel",
      budget: "Rozpočet",
      team: "Tím",
      environment: "Podmienky",
      milestones: "Míľniky",
      quality: "Kvalita",
      result: "Výsledek",
      customer: "Zákazník",
      resources: "Zdroje",
      risks-opportunities: "Rizika + Príležitosti",
      time: "Čas",
    ),
  ),
  ru: (
    title: "The Project Canvas",
    meta-labels: (
      "created-by": "Создано",
      "created-where": "Место",
      "created-when": "Дата",
    ),
    captions: (
      purpose: "Цель",
      budget: "Бюджет",
      team: "Команда",
      environment: "Условия",
      milestones: "Основные этапы",
      quality: "Качество",
      result: "Результаты",
      customer: "Клиент",
      resources: "Ресурсы",
      risks-opportunities: "Риски + шансы",
      time: "Время",
    ),
  ),
  vi: (
    title: "The Project Canvas",
    meta-labels: (
      "created-by": "Được tạo bởi",
      "created-where": "Nơi tạo",
      "created-when": "Thời điểm tạo",
    ),
    captions: (
      purpose: "Mục đích",
      budget: "Ngân sách",
      team: "Nhóm dự án",
      environment: "Môi trường",
      milestones: "Cột mốc",
      quality: "Chất lượng",
      result: "Kết quả",
      customer: "Khách hàng",
      resources: "Nguồn lực",
      risks-opportunities: "Rủi ro & cơ hội",
      time: "Thời gian",
    ),
  ),
  pt: (
    title: "The Project Canvas",
    meta-labels: (
      "created-by": "Criado por",
      "created-where": "Criado onde",
      "created-when": "Criado quando",
    ),
    captions: (
      purpose: "Propósito",
      budget: "Orçamento",
      team: "Equipe",
      environment: "Condições",
      milestones: "Marcos",
      quality: "Qualidade",
      result: "Resultado",
      customer: "Cliente",
      resources: "Recursos",
      risks-opportunities: "Oportunidades + Riscos",
      time: "Tempo",
    ),
  ),
  tr: (
    title: "The Project Canvas",
    meta-labels: (
      "created-by": "Hazırlayan",
      "created-where": "Hazırlanma yeri",
      "created-when": "Hazırlanma zamanı",
    ),
    captions: (
      purpose: "Amaç",
      budget: "Bütçe",
      team: "Takım",
      environment: "Çevre koşulları",
      milestones: "Dönüm noktaları",
      quality: "Kalite",
      result: "Sonuç",
      customer: "Müşteri",
      resources: "Kaynaklar",
      risks-opportunities: "Riskler + Fırsatlar",
      time: "Zaman",
    ),
  ),
)

/// Converts a JSON data value (string or array of strings) into content.
/// Arrays are rendered as a bullet list (SPEC RD-3). Per-language objects
/// are resolved by 'from-data' before this function is called.
#let to-content(value) = if type(value) == array {
  list(..value)
} else {
  value
}

/// Caption badge in the accent color of its grid region (SPEC RL-4).
#let canvas-caption(caption, color, size: 8.5pt) = box(
  fill: color,
  radius: 4pt,
  inset: (x: 7pt, y: 2.5pt),
  text(size: size, weight: "bold", fill: white, caption),
)

/// One canvas cell: caption badge above the field content. Empty cells
/// (missing field) render as blank canvas area to fill in.
#let canvas-cell(caption, body, color) = if body == none {
  []
} else {
  stack(spacing: 5pt, canvas-caption(caption, color), body)
}


/// Renders the project canvas document (OTF layout, SPEC RL-4).
///
/// title:: canvas title; `auto` resolves to the localized title (RD-6)
/// project-title:: name of the project, shown in the header (meta.title)
/// meta:: optional metadata footer line, e.g. created-by/where/when (RD-3)
/// locale:: language switch for built-in strings (RD-6)
/// fields:: named arguments; standard keys (otf-field-keys) are placed in
///   their fixed canvas slot, any other name becomes an extra field whose
///   caption is localized via the locale dictionaries (fallback: the
///   given name)
/// -> content
#let project-canvas(
  title: auto,
  project-title: none,
  meta: none,
  locale: "en",
  ..fields,
) = {
  assert(
    otf-locales.keys().contains(locale),
    message: "Unsupported locale: " + locale,
  )
  let loc = otf-locales.at(locale)
  let colors = canvas-colors
  let canvas-title = if title == auto { loc.title } else { title }

  // Split the named arguments into standard slots and extra fields.
  let std = (:)
  let extras = ()
  // Extra field captions are localized via the locale dictionaries,
  // keyed by the caption as authored (fallback: the authored caption).
  let extra-captions = loc.at("extra-captions", default: (:))
  let caption-for(name) = extra-captions.at(name, default: name)
  for (name, body) in fields.named().pairs() {
    if otf-field-keys.contains(name) {
      std.insert(name, body)
    } else {
      extras.push((caption: caption-for(name), body: body))
    }
  }
  let cell(key, color) = {
    let caption = loc.captions.at(key)
    canvas-cell(caption, std.at(key, default: none), color)
  }

  set page(paper: "a4", flipped: true, margin: 1.2cm)
  set text(font: canvas-fonts, size: 9.5pt, lang: locale)

  // Extra fields are appended as full-width rows.
  let overflow = if extras.len() > 0 {
    range(0, extras.len()).map(i => grid.cell(
      colspan: 6,
      canvas-cell(extras.at(i).caption, extras.at(i).body, colors.gray),
    ))
  } else {
    ()
  }

  block(height: 100%, grid(
    columns: (1fr, 1fr, 1fr, 1fr, 1fr, 1fr),
    rows: (auto, 0.92fr, 1.5fr, 1.45fr, 1.5fr, 1fr),
    inset: 8pt,
    stroke: 0.5pt + colors.gray,
    align: top,

    // Header band (RL-4): canvas title badge left, project title center,
    // metadata right.
    grid.cell(colspan: 6, stroke: none, {
      grid(
        columns: (1fr, 1fr, 1fr),
        align: (left + bottom, center + bottom, right + bottom),
        canvas-caption(canvas-title, colors.orange, size: 15pt),
        if project-title != none {
          text(size: 12pt, weight: "bold", project-title)
        },
        if meta != none {
          align(right, text(size: 8pt, fill: colors.gray, meta))
        },
      )
    }),

    // Purpose band: full width below the header (RL-4).
    grid.cell(colspan: 6, cell("purpose", colors.purple)),

    // Main grid: six equal columns (RL-4). Budget and team fill the two
    // left columns of the first main row; environs and waypoints the two
    // center columns (waypoints spanning two rows); quality spans the two
    // right columns with result and customer side by side below it.
    grid.cell(rowspan: 2, cell("budget", colors.yellow)),
    grid.cell(rowspan: 2, cell("team", colors.yellow)),
    grid.cell(rowspan: 2, cell("environment", colors.blue)),
    grid.cell(rowspan: 3, cell("milestones", colors.blue)),
    grid.cell(colspan: 2, cell("quality", colors.green)),
    grid.cell(rowspan: 2, cell("result", colors.green)),
    grid.cell(rowspan: 2, cell("customer", colors.green)),

    // Middle row: resources spans the two left columns,
    // risks + opportunities in the third column.
    grid.cell(colspan: 2, cell("resources", colors.yellow)),
    cell("risks-opportunities", colors.blue),

    // Bottom row: time spans the full width (deviation from the
    // reference, confirmed by the user); further extra fields are
    // appended as full-width rows.
    grid.cell(colspan: 6, cell("time", colors.pink)),
    ..overflow,
  ))
}

/// Renders the project canvas from schema-compliant JSON data
/// (SPEC RC-3, schema: template/project-canvas-0.1.0-schema.json).
///
/// data:: parsed JSON data, compliant with the JSON schema
/// -> content
#let from-data(data) = {
  let meta-obj = data.at("meta", default: (:))

  // Language switch (SPEC RD-6): selects localized title and captions.
  let locale = meta-obj.at("locale", default: "en")
  assert(
    otf-locales.keys().contains(locale),
    message: "Unsupported locale: " + locale,
  )
  let loc = otf-locales.at(locale)

  // Resolve a per-language value (dictionary keyed by locale tags, RD-6)
  // to the entry of the selected locale. Fallback order: the selected
  // locale, then 'en', then the first entry.
  let pick(value) = if type(value) == dictionary {
    assert(value.len() > 0, message: "Empty per-language value")
    let match = value.at(locale, default: value.at("en", default: none))
    if match == none { value.pairs().first().at(1) } else { match }
  } else {
    value
  }

  let fields = (:)
  for field in data.fields {
    let caption = field.at("caption", default: none)
    let name = none
    if caption == none {
      // Standard field: place it in its fixed canvas slot (RD-6).
      let key = field.at("key", default: none)
      assert(key != none, message: "Canvas field needs 'caption' or 'key'")
      assert(
        loc.captions.keys().contains(key),
        message: "Unknown standard field key: " + key,
      )
      name = key
    } else if type(caption) == dictionary {
      // Per-language caption object (RD-1): resolved automatically.
      name = pick(caption)
    } else {
      // Plain caption; extra fields are localized via the locale
      // dictionaries inside 'project-canvas' (RD-1a).
      name = caption
    }
    // Per-language content objects are resolved automatically (RD-3).
    fields.insert(name, to-content(pick(field.content)))
  }

  // Optional metadata in the right header zone (SPEC RD-3), localized
  // via RD-6: created-by on the first line, created-where/when below.
  let meta-lines = ()
  if "created-by" in data {
    meta-lines.push(
      [#(loc.meta-labels.at("created-by")): #(data.at("created-by"))],
    )
  }
  let line2 = ()
  if "created-where" in data {
    line2.push(
      [#(loc.meta-labels.at("created-where")): #(data.at("created-where"))],
    )
  }
  if "created-when" in data {
    line2.push(
      [#(loc.meta-labels.at("created-when")): #(data.at("created-when"))],
    )
  }
  if line2.len() > 0 {
    meta-lines.push(line2.join([ · ]))
  }
  let meta = if meta-lines.len() > 0 {
    stack(spacing: 2pt, ..meta-lines)
  } else {
    none
  }

  project-canvas(
    project-title: meta-obj.at("title", default: none),
    meta: meta,
    locale: locale,
    ..fields,
  )
}
