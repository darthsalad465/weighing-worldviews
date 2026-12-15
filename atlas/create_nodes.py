"""
Generates atlas/nodes.json — the human-editable, sound, 100%-complete data model
for the Weighing Worldviews (Eleventh Revision) Interactive Visual Atlas.

Anyone can add, edit, or remove nodes directly in atlas/nodes.json (or inside
the browser Atlas Editor) without touching any HTML or JavaScript!
"""

import json
import os
import re
from decimal import Decimal, ROUND_HALF_UP

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# 8 supported languages with BCP-47 speech codes and UI translations
LANGUAGES = {
    "en": {
        "name": "English",
        "speech": "en-US",
        "rtl": False,
        "ui": {
            "title": "Weighing Worldviews — Visual Atlas",
            "subtitle": "Interactive Map of All 23 Worldviews, Evidence Clusters, Stress-Tests & Math (Eleventh Revision)",
            "theme": "Theme",
            "language": "Language",
            "speak": "Speak Node",
            "stop": "Stop Speech",
            "tour": "Guided Tour",
            "tour_stop": "Stop Tour",
            "add_node": "+ Add Node",
            "edit_node": "Edit",
            "delete_node": "Remove",
            "export_json": "Export Map",
            "import_json": "Import Map",
            "reset_map": "Reset",
            "search": "Search nodes, religions, math...",
            "all_groups": "All Territories",
            "zoom_fit": "Fit Map",
            "sound_fx": "Chimes",
            "disclaimer": "Comparative scale only — not objective truth measurements. Click any glowing node to explore & listen. Summaries are rounded; the detail panel gives exact figures.",
            "connections": "Connected To",
            "section_ref": "Book Section",
            "metric": "Key Figure",
            "speed": "Voice Speed",
            "no_speech": "Speech synthesis is not supported in this browser.",
            "save": "Save Node",
            "cancel": "Cancel",
            "new_node_title": "Add Custom Node to Map",
            "edit_node_title": "Edit Node",
            "field_title": "Title",
            "field_metric": "Badge / Metric (optional)",
            "field_group": "Territory",
            "field_section": "Section / Source",
            "field_summary": "Short Summary (spoken aloud)",
            "field_detail": "Deep Explanation",
            "back_book": "Read Book",
            "open_engine": "Open Calculator",
        },
    },
    "es": {
        "name": "Español",
        "speech": "es-ES",
        "rtl": False,
        "ui": {
            "title": "Sopesando Cosmovisiones — Atlas Visual",
            "subtitle": "Mapa Interactivo de las 23 Cosmovisiones, Evidencias y Pruebas Matemáticas (11.ª Revisión)",
            "theme": "Tema",
            "language": "Idioma",
            "speak": "Escuchar",
            "stop": "Detener",
            "tour": "Tour Guiado",
            "tour_stop": "Parar Tour",
            "add_node": "+ Añadir Nodo",
            "edit_node": "Editar",
            "delete_node": "Eliminar",
            "export_json": "Exportar",
            "import_json": "Importar",
            "reset_map": "Reiniciar",
            "search": "Buscar nodos, religiones, matemáticas...",
            "all_groups": "Todos los Territorios",
            "zoom_fit": "Ajustar Mapa",
            "sound_fx": "Sonidos",
            "disclaimer": "Escala comparativa únicamente, no mediciones objetivas de verdad. Haz clic en cualquier nodo para explorar y escuchar. Los resúmenes están redondeados; el panel de detalle da las cifras exactas.",
            "connections": "Conectado Con",
            "section_ref": "Sección del Libro",
            "metric": "Dato Clave",
            "speed": "Velocidad",
            "no_speech": "La síntesis de voz no está disponible en este navegador.",
            "save": "Guardar",
            "cancel": "Cancelar",
            "new_node_title": "Añadir Nodo al Mapa",
            "edit_node_title": "Editar Nodo",
            "field_title": "Título",
            "field_metric": "Dato / Porcentaje",
            "field_group": "Territorio",
            "field_section": "Sección / Fuente",
            "field_summary": "Resumen Breve (leído en voz alta)",
            "field_detail": "Explicación Detallada",
            "back_book": "Leer Libro",
            "open_engine": "Abrir Calculadora",
        },
    },
    "fr": {
        "name": "Français",
        "speech": "fr-FR",
        "rtl": False,
        "ui": {
            "title": "Peser les Visions du Monde — Atlas Visuel",
            "subtitle": "Carte Interactive des 23 Visions du Monde, Preuves et Tests Mathématiques (11e Révision)",
            "theme": "Thème",
            "language": "Langue",
            "speak": "Écouter",
            "stop": "Arrêter",
            "tour": "Visite Guidée",
            "tour_stop": "Arrêter",
            "add_node": "+ Ajouter",
            "edit_node": "Modifier",
            "delete_node": "Supprimer",
            "export_json": "Exporter",
            "import_json": "Importer",
            "reset_map": "Réinitialiser",
            "search": "Rechercher nœuds, religions, maths...",
            "all_groups": "Tous les Territoires",
            "zoom_fit": "Ajuster",
            "sound_fx": "Carillons",
            "disclaimer": "Échelle comparative uniquement — pas une mesure objective de vérité. Cliquez sur un nœud pour explorer et écouter. Les résumés sont arrondis ; le panneau de détail donne les chiffres exacts.",
            "connections": "Connecté à",
            "section_ref": "Section du Livre",
            "metric": "Chiffre Clé",
            "speed": "Vitesse",
            "no_speech": "La synthèse vocale n'est pas prise en charge par ce navigateur.",
            "save": "Enregistrer",
            "cancel": "Annuler",
            "new_node_title": "Ajouter un Nœud",
            "edit_node_title": "Modifier le Nœud",
            "field_title": "Titre",
            "field_metric": "Badge / Chiffre",
            "field_group": "Territoire",
            "field_section": "Section / Source",
            "field_summary": "Résumé Court (lu à voix haute)",
            "field_detail": "Explication Détaillée",
            "back_book": "Lire le Livre",
            "open_engine": "Calculateur",
        },
    },
    "de": {
        "name": "Deutsch",
        "speech": "de-DE",
        "rtl": False,
        "ui": {
            "title": "Weltanschauungen Abwägen — Visueller Atlas",
            "subtitle": "Interaktive Karte aller 23 Weltanschauungen, Evidenzen und Stresstests (11. Revision)",
            "theme": "Design",
            "language": "Sprache",
            "speak": "Vorlesen",
            "stop": "Stopp",
            "tour": "Audio-Tour",
            "tour_stop": "Stopp",
            "add_node": "+ Knoten",
            "edit_node": "Bearbeiten",
            "delete_node": "Entfernen",
            "export_json": "Exportieren",
            "import_json": "Importieren",
            "reset_map": "Zurücksetzen",
            "search": "Knoten, Religionen, Mathe suchen...",
            "all_groups": "Alle Bereiche",
            "zoom_fit": "Einpassen",
            "sound_fx": "Klänge",
            "disclaimer": "Nur eine Vergleichsskala — keine objektive Wahrheitsmessung. Klicken Sie auf einen Knoten zum Erkunden & Anhören. Zusammenfassungen sind gerundet; das Detailfeld zeigt die genauen Werte.",
            "connections": "Verbunden mit",
            "section_ref": "Buchabschnitt",
            "metric": "Kennzahl",
            "speed": "Tempo",
            "no_speech": "Sprachausgabe wird in diesem Browser nicht unterstützt.",
            "save": "Speichern",
            "cancel": "Abbrechen",
            "new_node_title": "Neuen Knoten hinzufügen",
            "edit_node_title": "Knoten bearbeiten",
            "field_title": "Titel",
            "field_metric": "Kennzahl",
            "field_group": "Bereich",
            "field_section": "Abschnitt",
            "field_summary": "Kurzfassung (wird vorgelesen)",
            "field_detail": "Ausführliche Erklärung",
            "back_book": "Buch lesen",
            "open_engine": "Rechner öffnen",
        },
    },
    "pt": {
        "name": "Português",
        "speech": "pt-BR",
        "rtl": False,
        "ui": {
            "title": "Pesando Visões de Mundo — Atlas Visual",
            "subtitle": "Mapa Interativo das 23 Visões de Mundo, Evidências e Testes Matemáticos (11.ª Revisão)",
            "theme": "Tema",
            "language": "Idioma",
            "speak": "Ouvir",
            "stop": "Parar",
            "tour": "Tour Guiado",
            "tour_stop": "Parar Tour",
            "add_node": "+ Adicionar",
            "edit_node": "Editar",
            "delete_node": "Remover",
            "export_json": "Exportar",
            "import_json": "Importar",
            "reset_map": "Redefinir",
            "search": "Buscar nós, religiões, matemática...",
            "all_groups": "Todos os Territórios",
            "zoom_fit": "Ajustar",
            "sound_fx": "Sons",
            "disclaimer": "Apenas escala comparativa — não medições objetivas de verdade. Clique em qualquer nó para explorar e ouvir. Os resumos são arredondados; o painel de detalhes mostra os valores exatos.",
            "connections": "Conectado a",
            "section_ref": "Seção do Livro",
            "metric": "Dado Principal",
            "speed": "Velocidade",
            "no_speech": "Síntese de voz não suportada neste navegador.",
            "save": "Salvar",
            "cancel": "Cancelar",
            "new_node_title": "Adicionar Nó ao Mapa",
            "edit_node_title": "Editar Nó",
            "field_title": "Título",
            "field_metric": "Dado / Porcentagem",
            "field_group": "Território",
            "field_section": "Seção / Fonte",
            "field_summary": "Resumo Curto (lido em voz alta)",
            "field_detail": "Explicação Completa",
            "back_book": "Ler Livro",
            "open_engine": "Abrir Calculadora",
        },
    },
    "it": {
        "name": "Italiano",
        "speech": "it-IT",
        "rtl": False,
        "ui": {
            "title": "Pesare le Visioni del Mondo — Atlante Visivo",
            "subtitle": "Mappa Interattiva delle 23 Visioni del Mondo, Prove e Test Matematici (11ª Revisione)",
            "theme": "Tema",
            "language": "Lingua",
            "speak": "Ascolta",
            "stop": "Ferma",
            "tour": "Tour Guidato",
            "tour_stop": "Ferma Tour",
            "add_node": "+ Aggiungi",
            "edit_node": "Modifica",
            "delete_node": "Rimuovi",
            "export_json": "Esporta",
            "import_json": "Importa",
            "reset_map": "Ripristina",
            "search": "Cerca nodi, religioni, matematica...",
            "all_groups": "Tutti i Territori",
            "zoom_fit": "Adatta",
            "sound_fx": "Suoni",
            "disclaimer": "Solo scala comparativa — non misurazioni oggettive di verità. Clicca un nodo per esplorare e ascoltare. I riassunti sono arrotondati; il pannello dei dettagli riporta i valori esatti.",
            "connections": "Collegato a",
            "section_ref": "Sezione del Libro",
            "metric": "Dato Chiave",
            "speed": "Velocità",
            "no_speech": "Sintesi vocale non supportata in questo browser.",
            "save": "Salva",
            "cancel": "Annulla",
            "new_node_title": "Aggiungi Nodo",
            "edit_node_title": "Modifica Nodo",
            "field_title": "Titolo",
            "field_metric": "Dato",
            "field_group": "Territorio",
            "field_section": "Sezione",
            "field_summary": "Riassunto Breve (letto ad alta voce)",
            "field_detail": "Spiegazione Dettagliata",
            "back_book": "Leggi Libro",
            "open_engine": "Calcolatore",
        },
    },
    "zh": {
        "name": "中文 (简体)",
        "speech": "zh-CN",
        "rtl": False,
        "ui": {
            "title": "权衡世界观 — 视觉图谱",
            "subtitle": "涵盖全部23种世界观、证据群组与数学压力测试的互动地图（第十一修订版）",
            "theme": "主题",
            "language": "语言",
            "speak": "语音朗读",
            "stop": "停止朗读",
            "tour": "语音导览",
            "tour_stop": "停止导览",
            "add_node": "+ 添加节点",
            "edit_node": "编辑",
            "delete_node": "移除",
            "export_json": "导出图谱",
            "import_json": "导入图谱",
            "reset_map": "重置",
            "search": "搜索节点、宗教、数学...",
            "all_groups": "全部领域",
            "zoom_fit": "适应屏幕",
            "sound_fx": "音效",
            "disclaimer": "仅为比较尺度，并非客观真理测量。点击任意发光节点即可探索并收听语音讲解。摘要中的数字已四舍五入；详情面板给出精确数值。",
            "connections": "关联节点",
            "section_ref": "书中章节",
            "metric": "核心数据",
            "speed": "语速",
            "no_speech": "当前浏览器不支持语音朗读。",
            "save": "保存",
            "cancel": "取消",
            "new_node_title": "添加自定义节点",
            "edit_node_title": "编辑节点",
            "field_title": "标题",
            "field_metric": "关键数值",
            "field_group": "所属领域",
            "field_section": "章节来源",
            "field_summary": "简短摘要（语音朗读内容）",
            "field_detail": "详细说明",
            "back_book": "阅读全书",
            "open_engine": "打开计算器",
        },
    },
    "ar": {
        "name": "العربية",
        "speech": "ar-SA",
        "rtl": True,
        "ui": {
            "title": "موازنة الرؤى الكونية — الأطلس البصري",
            "subtitle": "خريطة تفاعلية لجميع الرؤى الكونية الـ23 والأدلة والاختبارات الرياضية (المراجعة الحادية عشرة)",
            "theme": "السمة",
            "language": "اللغة",
            "speak": "استماع",
            "stop": "إيقاف",
            "tour": "جولة صوتية",
            "tour_stop": "إيقاف الجولة",
            "add_node": "+ إضافة عقدة",
            "edit_node": "تعديل",
            "delete_node": "حذف",
            "export_json": "تصدير",
            "import_json": "استيراد",
            "reset_map": "إعادة ضبط",
            "search": "ابحث في العقد والأديان والرياضيات...",
            "all_groups": "جميع المجالات",
            "zoom_fit": "ملاءمة الخريطة",
            "sound_fx": "نغمات",
            "disclaimer": "مقياس مقارن فقط وليس قياساً موضوعياً للحقيقة. انقر على أي عقدة للاستكشاف والاستماع. الأرقام في الملخصات مقرّبة، ولوحة التفاصيل تعرض القيم الدقيقة.",
            "connections": "مرتبط بـ",
            "section_ref": "قسم الكتاب",
            "metric": "الرقم الرئيسي",
            "speed": "السرعة",
            "no_speech": "النطق الصوتي غير مدعوم في هذا المتصفح.",
            "save": "حفظ",
            "cancel": "إلغاء",
            "new_node_title": "إضافة عقدة جديدة",
            "edit_node_title": "تعديل العقدة",
            "field_title": "العنوان",
            "field_metric": "القيمة",
            "field_group": "المجال",
            "field_section": "القسم",
            "field_summary": "ملخص قصير (يُقرأ بصوت عالٍ)",
            "field_detail": "شرح مفصل",
            "back_book": "قراءة الكتاب",
            "open_engine": "الحاسبة التفاعلية",
        },
    },
}

GROUPS = [
    {"id": "core",       "color": "#E2A45B", "cx": 0,    "cy": 0,    "label": {"en": "Core Questions (Q1–Q3)", "es": "Preguntas Centrales", "fr": "Questions Centrales", "de": "Kernfragen (Q1–Q3)", "pt": "Perguntas Centrais", "it": "Domande Centrali", "zh": "核心问题 (Q1–Q3)", "ar": "الأسئلة الجوهرية"}},
    {"id": "worldviews", "color": "#4EA8DE", "cx": -460, "cy": -250, "label": {"en": "23 Worldviews & Religions", "es": "23 Cosmovisiones y Religiones", "fr": "23 Visions & Religions", "de": "23 Weltanschauungen", "pt": "23 Visões e Religiões", "it": "23 Visioni e Religioni", "zh": "23种世界观与宗教", "ar": "23 رؤية كونية وديناً"}},
    {"id": "evidence",   "color": "#52B788", "cx": 460,  "cy": -250, "label": {"en": "7 Evidence Clusters", "es": "7 Bloques de Evidencia", "fr": "7 Pôles de Preuves", "de": "7 Evidenz-Cluster", "pt": "7 Blocos de Evidência", "it": "7 Gruppi di Prove", "zh": "七大证据群组", "ar": "مجموعات الأدلة السبع"}},
    {"id": "rarity",     "color": "#C77DFF", "cx": 520,  "cy": 190,  "label": {"en": "Rarity & Simulation", "es": "Rareza y Simulación", "fr": "Rareté & Simulation", "de": "Seltenheit & Simulation", "pt": "Raridade e Simulação", "it": "Rarità e Simulazione", "zh": "生命罕见度与模拟假说", "ar": "الندرة والمحاكاة"}},
    {"id": "math",       "color": "#F28482", "cx": 0,    "cy": 380,  "label": {"en": "Math Stress-Tests & Flips", "es": "Pruebas Matemáticas", "fr": "Tests Mathématiques", "de": "Mathe-Stresstests", "pt": "Testes Matemáticos", "it": "Test Matematici", "zh": "数学压力测试与翻转", "ar": "الاختبارات الرياضية"}},
    {"id": "quantum",    "color": "#48CAE4", "cx": -520, "cy": 190,  "label": {"en": "Bonus Quantum Demo (Extra)", "es": "Demo Cuántica (Extra)", "fr": "Démo Quantique (Extra)", "de": "Quanten-Demo (Extra)", "pt": "Demo Quântica (Extra)", "it": "Demo Quantistica (Extra)", "zh": "量子模拟彩蛋（附加）", "ar": "عرض كمومي إضافي"}},
    {"id": "meta",       "color": "#F4D35E", "cx": 0,    "cy": -420, "label": {"en": "Fairness, AI Audit & Peace", "es": "Equidad, Auditoría IA y Paz", "fr": "Équité, Audit IA & Paix", "de": "Fairness, KI-Audit & Frieden", "pt": "Equidade, Auditoria IA e Paz", "it": "Equità, Audit IA e Pace", "zh": "公平性、AI审计与谦卑", "ar": "الإنصاف والتدقيق والتواضع"}},
]

_PCT = re.compile(r"~?(\d+)[.,](\d{2})(\s?%)")


def round_pct(text):
    """Round two-decimal percentages (42.96%, 42,96 %) to whole ones (~43%).

    Badges and summaries are the headline layer, and the inputs behind them are
    judgments, so they show whole percentages. The English detail panel keeps
    the exact figures so they can be checked against the book and the engine.
    """
    def sub(m):
        whole = int(Decimal(f"{m.group(1)}.{m.group(2)}").quantize(Decimal("1"), rounding=ROUND_HALF_UP))
        return f"~{whole}{m.group(3)}"
    return _PCT.sub(sub, text)


def node(nid, group, x, y, r, metric, section, title, summary, detail_en, connections):
    metric = round_pct(metric)
    summary = {lang: round_pct(text) for lang, text in summary.items()}
    return {
        "id": nid,
        "group": group,
        "x": x,
        "y": y,
        "r": r,
        "metric": metric,
        "section": section,
        "title": title,
        "summary": summary,
        "detail": detail_en,
        "connections": connections,
    }

NODES = [
    # --- 1. CORE QUESTIONS HUB ---
    node(
        "hub", "core", 0, 0, 44, "139k words · 23 branches", "Abstract · §9.22",
        {"en": "Weighing Worldviews", "es": "Sopesando Cosmovisiones", "fr": "Peser les Visions du Monde", "de": "Weltanschauungen Abwägen", "pt": "Pesando Visões de Mundo", "it": "Pesare le Visioni del Mondo", "zh": "权衡世界观", "ar": "موازنة الرؤى الكونية"},
        {
            "en": "An open comparative map of 23 worldviews, 71 graded claims, and 100,000 stress-tests. No single worldview holds a majority on public evidence alone.",
            "es": "Mapa comparativo abierto de 23 cosmovisiones, 71 proposiciones y 100,000 pruebas. Ninguna cosmovisión tiene mayoría por sí sola.",
            "fr": "Carte comparative ouverte de 23 visions du monde, 71 propositions et 100 000 simulations. Aucune vision ne détient la majorité seule.",
            "de": "Eine offene Vergleichskarte von 23 Weltanschauungen, 71 Thesen und 100.000 Simulationen. Keine einzelne Sichtweise hat eine Mehrheit.",
            "pt": "Mapa comparativo aberto de 23 visões de mundo, 71 proposições e 100.000 testes. Nenhuma visão detém maioria isoladamente.",
            "it": "Mappa comparativa aperta di 23 visioni del mondo, 71 proposizioni e 100.000 test. Nessuna visione detiene la maggioranza da sola.",
            "zh": "涵盖23种世界观、71项命题和10万次模拟的开放比较图谱。仅凭公共证据，没有任何单一世界观占据绝对多数。",
            "ar": "خريطة مقارنة مفتوحة لـ23 رؤية كونية و71 قضية و100 ألف محاكاة. لا تمتلك أي رؤية بمفردها أغلبية حاسمة بناءً على الأدلة العامة وحدها."
        },
        "Central synthesis of the Eleventh Revision (December 2026) by Jack Broda with ChatGPT 6.3 Astra, Claude Opus 5.5, and Gemini 4 Neon. Evaluates 23 mutually exclusive branches (including a 9% unconceived-alternatives catch-all). Percentages serve strictly as an explicit comparative scale, not objective truth measurements.",
        ["q1", "q2", "q3", "ladder", "equal5", "permissiveness"]
    ),
    node(
        "q1", "core", -135, -75, 28, "42.96%", "§9.22.2",
        {"en": "Q1: Universe Created?", "es": "Q1: ¿Universo Creado?", "fr": "Q1 : Univers Créé ?", "de": "Q1: Universum Erschaffen?", "pt": "Q1: Universo Criado?", "it": "Q1: Universo Creato?", "zh": "Q1：宇宙是被创造的吗？", "ar": "س1: هل خُلق الكون عمداً؟"},
        {
            "en": "Question 1 asks whether our observable universe was intentionally created—including by God, Deism, a limited mind, or a naturalistic simulator. Baseline: 42.96%.",
            "es": "La Pregunta 1 evalúa si nuestro universo fue creado intencionalmente, incluyendo a Dios, el deísmo o un simulador naturalista. Base: 42.96%.",
            "fr": "La question 1 demande si notre univers a été créé intentionnellement, incluant Dieu, le déisme ou un simulateur. Base : 42,96 %.",
            "de": "Frage 1 fragt, ob unser beobachtbares Universum absichtlich erschaffen wurde — durch Gott, Deismus oder einen Simulator. Basis: 42,96 %.",
            "pt": "A Pergunta 1 avalia se nosso universo foi criado intencionalmente, incluindo Deus, deísmo ou um simulador. Base: 42,96%.",
            "it": "La Domanda 1 chiede se il nostro universo sia stato creato intenzionalmente, inclusi Dio, deismo o simulazione. Base: 42,96%.",
            "zh": "问题1追问我们的可观测宇宙是否是有意创造的——包括上帝、自然神论、有限心智或自然主义模拟器。基准值：42.96%。",
            "ar": "يسأل السؤال الأول عما إذا كان كوننا المرصود قد صُنع عن قصد، بما يشمل الإله أو الربوبية أو محاكاة طبيعية. النسبة المرجعية: 42.96%."
        },
        "Under proportional residual allocation (named posterior ÷ 0.91): 42.96% reference, 44.85% with biological central split (h = 0.5). Rises to 59.71% if Bostromian simulation prior is set to 20%, separating Q1 sharply from Q2.",
        ["hub", "sim_branch", "q2", "q3"]
    ),
    node(
        "q2", "core", 135, -75, 28, "39.76%", "§9.22.2",
        {"en": "Q2: Ultimate Creator?", "es": "Q2: ¿Creador Último?", "fr": "Q2 : Créateur Ultime ?", "de": "Q2: Ultimativer Schöpfer?", "pt": "Q2: Criador Último?", "it": "Q2: Creatore Ultimo?", "zh": "Q2：终极实在有智慧基础吗？", "ar": "س2: هل للواقع النهائي أساس عاقل؟"},
        {
            "en": "Question 2 asks whether ultimate reality itself has an intelligent foundation—excluding naturalistic simulators, who still live inside a deeper universe. Baseline: 39.76%.",
            "es": "La Pregunta 2 evalúa si la realidad última tiene una base inteligente, excluyendo simuladores físicos. Base: 39.76%.",
            "fr": "La question 2 demande si la réalité ultime possède un fondement intelligent, en excluant les simulateurs physiques. Base : 39,76 %.",
            "de": "Frage 2 fragt, ob die letzte Wirklichkeit selbst geistig fundiert ist — ohne physische Simulatoren. Basis: 39,76 %.",
            "pt": "A Pergunta 2 avalia se a realidade última tem fundamento inteligente, excluindo simuladores físicos. Base: 39,76%.",
            "it": "La Domanda 2 chiede se la realtà ultima abbia un fondamento intelligente, escludendo i simulatori fisici. Base: 39,76%.",
            "zh": "问题2追问终极实在本身是否具有智慧基础——排除了依然生活在更深层自然宇宙中的模拟程序员。基准值：39.76%。",
            "ar": "يسأل السؤال الثاني عما إذا كان للواقع النهائي نفسه أساس عاقل، مع استبعاد المبرمجين الطبيعيين. النسبة المرجعية: 39.76%."
        },
        "Includes Perfect Theism (all 13 branches), Deism, and Limited Cosmic Mind; excludes Naturalistic Simulation. Reference: 39.76% (41.75% with bio split). Under Equal-5-Macro-Families: 37.15%.",
        ["hub", "q1", "perfect_theism", "deism_limited"]
    ),
    node(
        "q3", "core", 0, 145, 28, "43.09% / 46.30%", "§9.22.2",
        {"en": "Q3 / Q3*: Any Deity?", "es": "Q3 / Q3*: ¿Alguna Deidad?", "fr": "Q3 / Q3* : Une Divinité ?", "de": "Q3 / Q3*: Irgendeine Gottheit?", "pt": "Q3 / Q3*: Alguma Divindade?", "it": "Q3 / Q3*: Qualche Divinità?", "zh": "Q3 / Q3*：存在任何神明吗？", "ar": "س3: هل يوجد أي إله؟"},
        {
            "en": "Question 3 asks whether at least one deity exists: 43.09% excluding simulators (includes finite Buddhist and Jain devas), or 46.30% if creator-simulators count as gods.",
            "es": "La Pregunta 3 evalúa si existe al menos una deidad: 43.09% excluyendo simuladores, o 46.30% si los programadores cuentan como dioses.",
            "fr": "La question 3 demande s'il existe au moins une divinité : 43,09 % hors simulateurs, ou 46,30 % si les simulateurs comptent comme dieux.",
            "de": "Frage 3 fragt, ob mindestens eine Gottheit existiert: 43,09 % ohne Simulatoren oder 46,30 %, wenn Simulatoren als Götter zählen.",
            "pt": "A Pergunta 3 avalia se existe ao menos uma divindade: 43,09% sem simuladores, ou 46,30% incluindo simuladores como deuses.",
            "it": "La Domanda 3 chiede se esista almeno una divinità: 43,09% esclusi i simulatori, o 46,30% includendoli come dèi.",
            "zh": "问题3追问是否至少存在一位神明：不含模拟器为43.09%（包含佛教和耆那教的有限天神），若将模拟创造者算作神明则为46.30%。",
            "ar": "يسأل السؤال الثالث عما إذا كان هناك إله واحد على الأقل: 43.09% باستثناء المحاكين، أو 46.30% إذا عُدّ صانعو المحاكاة آلهة."
        },
        "Captures the philosophical boundary between classical/finite deities and advanced technological creators. Under Equal-5-Macro-Families, Q3 rises to 56.83% (Q3* = 58.33%).",
        ["hub", "q1", "q2", "eastern"]
    ),
    node(
        "ladder", "core", 0, -155, 24, "58.99% → 1.37%", "Table 85 · App. I.1",
        {"en": "9 Overlapping Propositions", "es": "9 Proposiciones", "fr": "9 Propositions", "de": "9 Stufen-Thesen", "pt": "9 Proposições", "it": "9 Proposizioni", "zh": "九层重叠命题阶梯", "ar": "9 قضايا متداخلة"},
        {
            "en": "From broad to specific: Mind fundamental (58.99%), Non-brute ground (49.27%), Q1 (42.96%), Q2 (39.76%), All-good God (20.79%), Specific revelation (8.01%), down to Nicene Christianity (1.37%).",
            "es": "De lo amplio a lo específico: mente fundamental (58.99%), base no bruta (49.27%), Dios perfecto (20.79%), revelación específica (8.01%), cristianismo niceno (1.37%).",
            "fr": "Du général au spécifique : esprit fondamental (58,99 %), Dieu parfait (20,79 %), révélation spécifique (8,01 %), christianisme nicéen (1,37 %).",
            "de": "Vom Breiten zum Spezifischen: Geist fundamental (58,99 %), vollkommener Gott (20,79 %), spezifische Offenbarung (8,01 %), nizänisches Christentum (1,37 %).",
            "pt": "Do amplo ao específico: mente fundamental (58,99%), Deus perfeito (20,79%), revelação específica (8,01%), cristianismo niceno (1,37%).",
            "it": "Dal generale allo specifico: mente fondamentale (58,99%), Dio perfetto (20,79%), rivelazione specifica (8,01%), cristianesimo niceno (1,37%).",
            "zh": "从宽泛到具体：意识是根本（58.99%）、非蛮横基础（49.27%）、全善全能上帝（20.79%）、特定启示（8.01%），一直到尼西亚基督教（1.37%）。",
            "ar": "من العام إلى الخاص: الوعي أساسي (58.99%)، الإله الكامل (20.79%)، الوحي المحدد (8.01%)، وصولاً إلى المسيحية النيقية (1.37%)."
        },
        "Table 85 (synced 100% with the browser calculator): Proposition 8 (8.01%) excludes 'Vindication only' (1.79% named), which posits divine vindication of Jesus without propositional revelation.",
        ["hub", "perfect_theism", "religions", "mind_ev"]
    ),

    # --- 2. ALL 23 WORLDVIEWS & RELIGIONS ---
    node(
        "nat_unsim", "worldviews", -340, -160, 30, "29.79%", "§9.12 · §9.22",
        {"en": "Unsimulated Physicalism", "es": "Fisicalismo No Simulado", "fr": "Physicalisme Non Simulé", "de": "Unsimulierter Physikalismus", "pt": "Fisicalismo Não Simulado", "it": "Fisicalismo Non Simulato", "zh": "非模拟物理主义", "ar": "المادية غير المحاكاة"},
        {
            "en": "The single largest branch in the baseline at 29.79%: physical matter and laws are fundamental, with no creator and no simulator. Sits on the 3-family Pareto frontier.",
            "es": "La rama individual más grande en la base (29.79%): la materia y las leyes físicas son fundamentales, sin creador ni simulador.",
            "fr": "La plus grande branche de base (29,79 %) : la matière et les lois physiques sont fondamentales, sans créateur ni simulateur.",
            "de": "Der größte Einzelzweig in der Basis (29,79 %): Materie und Naturgesetze sind fundamental, ohne Schöpfer oder Simulator.",
            "pt": "O maior ramo individual na base (29,79%): matéria e leis físicas são fundamentais, sem criador nem simulador.",
            "it": "Il singolo ramo più grande nella base (29,79%): materia e leggi fisiche sono fondamentali, senza creatore né simulatore.",
            "zh": "基准模型中最大的单一分支（29.79%）：物理物质与定律是根本的，没有创造者也没有模拟器。位于三大家族帕累托前沿上。",
            "ar": "أكبر فرع منفرد في النموذج المرجعي (29.79%): المادة والقوانين الفيزيائية أساسية بلا خالق أو محاكاة."
        },
        "Prior 0.27 (carved from Revision IX's 0.31 physicalism prior). Baseline likelihood product = 1.000. Strong on causal continuity and zero-anomaly physics; challenged by cosmic fine-tuning and the hard problem of consciousness.",
        ["hub", "russellian", "sim_branch", "pareto", "equal5"]
    ),
    node(
        "russellian", "worldviews", -520, -110, 24, "10.42%", "§4.10 · §9.22",
        {"en": "Russellian Naturalism", "es": "Naturalismo Russelliano", "fr": "Naturalisme Russellien", "de": "Russell'scher Naturalismus", "pt": "Naturalismo Russelliano", "it": "Naturalismo Russelliano", "zh": "罗素式自然主义", "ar": "الطبيعانية الراسلية"},
        {
            "en": "Naturalism where basic physical entities carry intrinsic proto-experiential qualities (panpsychism). Holds 10.42% and sits on the Pareto frontier, though challenged by the combination problem.",
            "es": "Naturalismo donde lo físico tiene cualidades proto-mentales intrínsecas (10.42%). Destaca en conciencia, pero enfrenta el problema de la combinación.",
            "fr": "Naturalisme où le physique possède des qualités proto-mentales intrinsèques (10,42 %), confronté au problème de la combinaison.",
            "de": "Naturalismus mit intrinsischen proto-mentalen Eigenschaften der Materie (10,42 %), herausgefordert durch das Kombinationsproblem.",
            "pt": "Naturalismo em que a matéria possui qualidades proto-mentais intrínsecas (10,42%), desafiado pelo problema da combinação.",
            "it": "Naturalismo in cui la materia possiede qualità proto-mentali intrinseche (10,42%), sfidato dal problema della combinazione.",
            "zh": "认为基本物理实体本身具有内在原意识属性的自然主义（10.42%）。位于帕累托前沿，但面临“意识组合难题”。",
            "ar": "طبيعانية ترى أن المادة تحمل خصائص أولية للوعي (10.42%)، وتواجه مشكلة التركيب."
        },
        "Prior 0.07; Mind LR = 1.35. Together with Unsimulated Physicalism (29.79%) and Naturalistic Simulation (2.92%), total Naturalism = 43.13% baseline (dropping to 20.10% under Equal-5-Macro-Families).",
        ["nat_unsim", "mind_ev", "pareto", "idealism"]
    ),
    node(
        "sim_branch", "worldviews", -255, -265, 22, "2.92%", "§4.27 · §9.22.1",
        {"en": "Naturalistic Simulation", "es": "Simulación Naturalista", "fr": "Simulation Naturaliste", "de": "Naturalistische Simulation", "pt": "Simulação Naturalista", "it": "Simulazione Naturalistica", "zh": "自然主义模拟分支", "ar": "المحاكاة الطبيعية"},
        {
            "en": "Our universe is a computer simulation run by finite physical beings in a naturalistic base reality. Starts at 4% prior and ends at 2.92%—but separates Q1 from Q2.",
            "es": "Nuestro universo es una simulación creada por seres físicos en una realidad base naturalista. 2.92% en la base, pero separa Q1 de Q2.",
            "fr": "Notre univers est une simulation créée par des êtres physiques dans une réalité de base naturaliste (2,92 %), séparant Q1 de Q2.",
            "de": "Unser Universum ist eine Simulation physischer Wesen in einer naturalistischen Basisrealität (2,92 %) — trennt Q1 von Q2.",
            "pt": "Nosso universo é uma simulação feita por seres físicos em uma realidade base naturalista (2,92%), separando Q1 de Q2.",
            "it": "Il nostro universo è una simulazione creata da esseri fisici in una realtà di base naturalistica (2,92%), separando Q1 da Q2.",
            "zh": "我们的宇宙是由更深层自然界中的有限物理生命运行的计算机模拟。基准值2.92%，但它将Q1（宇宙被造）与Q2（终极上帝）彻底分开。",
            "ar": "كوننا محاكاة حاسوبية يديرها كائنات فيزيائية في واقع أساسي طبيعي (2.92%)، وهو ما يفصل السؤال الأول عن الثاني."
        },
        "Prior 0.04; Order 1.08, Mind 0.80, Pain 0.90, Hidden 1.00, Mech 0.85. Sweeping its prior from 1% to 20% pushes Q1 from 40.06% to 59.71% while Q2 stays near 40–43%.",
        ["q1", "nat_unsim", "bostrom", "quantum_wall"]
    ),
    node(
        "perfect_theism", "worldviews", -420, -340, 30, "18.92% (13 branches)", "Ch. 4–7 · §9.12",
        {"en": "Perfect Theism (13 Branches)", "es": "Teísmo Perfecto (13 Ramas)", "fr": "Théisme Parfait (13 Branches)", "de": "Vollkommener Theismus (13)", "pt": "Teísmo Perfeito (13 Ramos)", "it": "Teismo Perfetto (13 Rami)", "zh": "完美有神论（13分支）", "ar": "الألوهية الكاملة (13 فرعاً)"},
        {
            "en": "An omnipotent, omniscient, perfectly good Creator across 13 sub-branches (generic theism 9.84% plus major religions). Total: 18.92% baseline, on the Pareto frontier.",
            "es": "Un Creador omnipotente, omnisciente y perfectamente bueno en 13 sub-ramas (teísmo genérico 9.84% más religiones). Total: 18.92%.",
            "fr": "Un Créateur omnipotent, omniscient et parfaitement bon sur 13 sous-branches (théisme générique 9,84 % + religions). Total : 18,92 %.",
            "de": "Ein allmächtiger, allwissender, vollkommen guter Schöpfer über 13 Zweige (generischer Theismus 9,84 % + Religionen). Gesamt: 18,92 %.",
            "pt": "Um Criador onipotente, onisciente e perfeitamente bom em 13 sub-ramos (teísmo genérico 9,84% + religiões). Total: 18,92%.",
            "it": "Un Creatore onnipotente, onnisciente e perfettamente buono in 13 rami (teismo generico 9,84% + religioni). Totale: 18,92%.",
            "zh": "包含全能、全知、全善造物主的13个分支（泛有神论占9.84%加上各大宗教）。总计18.92%，位于帕累托前沿。",
            "ar": "خالق قادر وعليم وخير مطلق عبر 13 فرعاً (الألوهية العامة 9.84% زائد الأديان الكبرى). المجموع: 18.92%."
        },
        "Prior 0.28. Gains from Order (1.38×) and Mind (1.60×); penalized by Suffering (0.50×), Hiddenness (0.60×), and Mechanisms (0.82×). Generic / No Specified Revelation alone holds 9.84%.",
        ["q2", "religions", "order_ev", "suffering_ev", "pareto"]
    ),
    node(
        "religions", "worldviews", -610, -395, 25, "Bud 2.06% · Jud 1.79% · Chr 1.25% · Isl 1.21%", "Ch. 5–7",
        {"en": "World Religions Compared", "es": "Religiones del Mundo", "fr": "Religions du Monde", "de": "Weltreligionen im Vergleich", "pt": "Religiões do Mundo", "it": "Religioni del Mondo", "zh": "各大宗教对比", "ar": "الأديان الكبرى"},
        {
            "en": "Every tradition faces the same historical and textual tests: Buddhism (2.06%), Judaism (1.79%), Nicene Christianity (1.25%), Islam (1.21%), Theistic Vedanta (1.21%), Jainism (0.97%), Sikhism, Bahai, LDS.",
            "es": "Cada tradición pasa las mismas pruebas históricas: Budismo (2.06%), Judaísmo (1.79%), Cristianismo Niceno (1.25%), Islam (1.21%), Vedanta (1.21%), Jainismo (0.97%).",
            "fr": "Chaque tradition subit les mêmes tests historiques : Bouddhisme (2,06 %), Judaïsme (1,79 %), Christianisme nicéen (1,25 %), Islam (1,21 %), Vedanta (1,21 %).",
            "de": "Jede Tradition durchläuft dieselben historischen Tests: Buddhismus (2,06 %), Judentum (1,79 %), nizänisches Christentum (1,25 %), Islam (1,21 %), Vedanta (1,21 %).",
            "pt": "Cada tradição passa pelos mesmos testes históricos: Budismo (2,06%), Judaísmo (1,79%), Cristianismo Niceno (1,25%), Islamismo (1,21%), Vedanta (1,21%).",
            "it": "Ogni tradizione affronta gli stessi test storici: Buddhismo (2,06%), Ebraismo (1,79%), Cristianesimo niceno (1,25%), Islam (1,21%), Vedanta (1,21%).",
            "zh": "所有宗教接受统一的历史与文本检验：佛教（2.06%）、犹太教（1.79%）、尼西亚基督教（1.25%）、伊斯兰教（1.21%）、有神论吠檀多（1.21%）、耆那教（0.97%）。",
            "ar": "تخضع كل الديانات للاختبارات التاريخية نفسها: البوذية (2.06%)، اليهودية (1.79%)، المسيحية النيقية (1.25%)، الإسلام (1.21%)، الفيدانتا (1.21%)."
        },
        "Christianity is decomposed into C0–C4 (Vindication only 1.79%, Non-Nicene 0.33%, Nicene C2–C4 combined 1.25%). Under the Round 3 AI panel recalculation (Table 84), Nicene Christianity and Judaism move ahead of Buddhism and Islam.",
        ["perfect_theism", "history_ev", "eastern", "ladder"]
    ),
    node(
        "deism_limited", "worldviews", -595, -265, 24, "17.26% combined", "§9.12",
        {"en": "Deism & Limited Mind", "es": "Deísmo y Mente Limitada", "fr": "Déisme & Esprit Limité", "de": "Deismus & Begrenzter Geist", "pt": "Deísmo e Mente Limitada", "it": "Deismo e Mente Limitata", "zh": "自然神论与有限心智", "ar": "الربوبية والعقل المحدود"},
        {
            "en": "Deism (8.58%) and Limited Cosmic Mind (8.68%) gain from cosmic order and consciousness while avoiding the heaviest penalties of suffering and hiddenness.",
            "es": "El Deísmo (8.58%) y la Mente Cósmica Limitada (8.68%) ganan en orden y conciencia mientras evitan gran parte del problema del sufrimiento.",
            "fr": "Le Déisme (8,58 %) et l'Esprit Cosmique Limité (8,68 %) profitent de l'ordre et de la conscience tout en évitant le coût du mal.",
            "de": "Deismus (8,58 %) und Begrenzter Kosmischer Geist (8,68 %) punkten bei Ordnung und Bewusstsein, meiden aber hohe Leidenskosten.",
            "pt": "Deísmo (8,58%) e Mente Cósmica Limitada (8,68%) ganham em ordem e consciência enquanto evitam grande parte do custo do sofrimento.",
            "it": "Deismo (8,58%) e Mente Cosmica Limitata (8,68%) guadagnano su ordine e coscienza evitando gran parte del costo della sofferenza.",
            "zh": "自然神论（8.58%）与有限宇宙心智（8.68%）从宇宙秩序和意识中受益，同时避开了全善神面临的苦难与隐蔽性重罚。",
            "ar": "الربوبية (8.58%) والعقل الكوني المحدود (8.68%) يستفيدان من النظام والوعي ويتجنبان وطأة مشكلة الشر."
        },
        "Together with Perfect Theism (18.92%), they form Purposive Ultimate Reality (36.18% baseline; 33.81% under Equal-5-Macro-Families, where it overtakes Naturalism).",
        ["q2", "suffering_ev", "global_map", "equal5"]
    ),
    node(
        "idealism", "worldviews", -660, -145, 22, "8.66% (Idealism + Axiarch.)", "§7.9 · §9.12",
        {"en": "Idealism & Axiarchism", "es": "Idealismo y Axiarquismo", "fr": "Idéalisme & Axiarchisme", "de": "Idealismus & Axiarchismus", "pt": "Idealismo e Axiarquismo", "it": "Idealismo e Assiarchismo", "zh": "唯心论与价值创世论", "ar": "المثالية والمبدئية القيمية"},
        {
            "en": "Impersonal non-naturalism: Idealism including Advaita Vedanta (7.08%, consciousness is ultimate) and Axiarchism (1.58%, reality exists because it is ethically good).",
            "es": "No-naturalismo impersonal: Idealismo incluido Advaita Vedanta (7.08%) y Axiarquismo (1.58%, la realidad existe por su valor ético).",
            "fr": "Non-naturalisme impersonnel : Idéalisme dont l'Advaita Vedanta (7,08 %) et Axiarchisme (1,58 %).",
            "de": "Unpersönlicher Nicht-Naturalismus: Idealismus inkl. Advaita Vedanta (7,08 %) und Axiarchismus (1,58 %).",
            "pt": "Não-naturalismo impessoal: Idealismo incluindo Advaita Vedanta (7,08%) e Axiarquismo (1,58%).",
            "it": "Non-naturalismo impersonale: Idealismo incluso Advaita Vedanta (7,08%) e Assiarchismo (1,58%).",
            "zh": "非人格非自然主义：包括不二论吠檀多在内的唯心论（7.08%，意识是终极实在）与价值创世论（1.58%）。",
            "ar": "اللاطبيعانية غير الشخصية: المثالية بما فيها أدفايتا فيدانتا (7.08%) والمبدئية القيمية (1.58%)."
        },
        "Idealism earns 1.50× on Mind and avoids personal hiddenness, but pays 0.75× on Mechanisms for neural-correlate dependence. Axiarchism pays 0.40× on Suffering.",
        ["russellian", "mind_ev", "global_map"]
    ),
    node(
        "eastern", "worldviews", -655, -25, 22, "3.03% (Bud. + Jain.)", "Ch. 7 · §9.12",
        {"en": "Buddhism & Jainism", "es": "Budismo y Jainismo", "fr": "Bouddhisme & Jaïnisme", "de": "Buddhismus & Jainismus", "pt": "Budismo e Jainismo", "it": "Buddhismo e Giainismo", "zh": "佛教与耆那教", "ar": "البوذية والجاينية"},
        {
            "en": "Non-theistic Eastern traditions with karma, rebirth, and finite gods: Traditional Buddhism (2.06%) and Jainism (0.97%). Included in Q3 (deities) but not Q2 (Creator).",
            "es": "Tradiciones orientales no teístas con karma, renacimiento y deidades finitas: Budismo (2.06%) y Jainismo (0.97%).",
            "fr": "Traditions orientales non théistes avec karma, renaissance et dieux finis : Bouddhisme (2,06 %) et Jaïnisme (0,97 %).",
            "de": "Nicht-theistische östliche Traditionen mit Karma, Wiedergeburt und endlichen Göttern: Buddhismus (2,06 %) und Jainismus (0,97 %).",
            "pt": "Tradições orientais não teístas com carma, renascimento e deuses finitos: Budismo (2,06%) e Jainismo (0,97%).",
            "it": "Tradizioni orientali non teiste con karma, rinascita e dèi finiti: Buddhismo (2,06%) e Giainismo (0,97%).",
            "zh": "包含业力、轮回与有限天神的非有神论东方传统：传统佛教（2.06%）与耆那教（0.97%）。计入Q3（存在神明）但不计入Q2（终极造物主）。",
            "ar": "تقاليد شرقية غير توحيدية تشمل الكارما والتناسخ وآلهة محدودة: البوذية (2.06%) والجاينية (0.97%)."
        },
        "Round 3 AI panel noted that applying a symmetric 0.75× Mechanisms penalty for brain-memory dependence reduces Buddhism from 2.06% to ~1.1% (Table 84).",
        ["q3", "religions", "global_map"]
    ),
    node(
        "global_map", "worldviews", -465, -455, 20, "5 Global Frameworks", "§7.9 · Table 39b",
        {"en": "Global Metaphysics Map", "es": "Mapa Metafísico Global", "fr": "Métaphysique Globale", "de": "Globale Metaphysik", "pt": "Metafísica Global", "it": "Metafisica Globale", "zh": "全球形而上学映射", "ar": "الميتافيزيقا العالمية"},
        {
            "en": "Maps five major traditions cleanly onto the partition without double-counting: Spinozistic pantheism, process panentheism, Daoism, Confucian Tian, and African high-god traditions.",
            "es": "Mapea cinco grandes tradiciones sin doble conteo: panteísmo de Spinoza, panenteísmo procesual, taoísmo, Tian confuciano y tradiciones africanas.",
            "fr": "Intègre cinq grandes traditions sans double comptage : panthéisme de Spinoza, panenthéisme, taoïsme, Tian confucéen et traditions africaines.",
            "de": "Ordnet fünf große Traditionen ohne Doppelzählung ein: Spinoza-Pantheismus, Prozess-Panentheismus, Daoismus, Tian und afrikanische Traditionen.",
            "pt": "Mapeia cinco grandes tradições sem dupla contagem: panteísmo de Spinoza, panenteísmo, taoismo, Tian confuciano e tradições africanas.",
            "it": "Mappa cinque grandi tradizioni senza doppi conteggi: panteismo di Spinoza, panenteismo, taoismo, Tian confuciano e tradizioni africane.",
            "zh": "在不重复计算的前提下映射五大传统：斯宾诺莎泛神论、过程万有在神论、道家、儒家天命观及非洲至高神传统。",
            "ar": "يربط خمسة تقاليد كبرى دون ازدواجية: وحدة الوجود عند سبينوزا، لاهوت الصيرورة، الطاوية، الكونفوشيوسية، والتقاليد الأفريقية."
        },
        "Table 39b explicitly connects Spinoza (1677), Whitehead (1929), Hartshorne (1948), Daoist ziran, Confucian Tian, Yoruba Olodumare (Idowu 1962), and Akan Onyame (Wiredu 1998).",
        ["deism_limited", "idealism", "eastern"]
    ),
    node(
        "unconceived", "worldviews", -330, -30, 20, "9.00% catch-all", "§9.13.2",
        {"en": "Unconceived Alternatives", "es": "Alternativas No Concebidas", "fr": "Alternatives Non Conçues", "de": "Unbekannte Alternativen", "pt": "Alternativas Não Concebidas", "it": "Alternative Non Concepite", "zh": "尚未设想的替代可能", "ar": "بدائل لم تُتصوّر بعد"},
        {
            "en": "Reserves 9% probability mass for metaphysical realities humanity has not yet imagined—acknowledging human cognitive limits.",
            "es": "Reserva un 9% de probabilidad para realidades metafísicas que la humanidad aún no ha imaginado.",
            "fr": "Réserve 9 % de probabilité aux réalités métaphysiques que l'humanité n'a pas encore imaginées.",
            "de": "Reserviert 9 % Wahrscheinlichkeit für metaphysische Möglichkeiten, die Menschen noch nicht erdacht haben.",
            "pt": "Reserva 9% de probabilidade para realidades metafísicas que a humanidade ainda não imaginou.",
            "it": "Riserva il 9% di probabilità a realtà metafisiche che l'umanità non ha ancora immaginato.",
            "zh": "保留9%的概率空间给人类尚未想象到的终极实在可能性——诚实承认人类认知的局限。",
            "ar": "يخصص 9% لاحتمالات ميتافيزيقية لم يتصورها العقل البشري بعد اعترافاً بحدود المعرفة البشرية."
        },
        "Headline questions Q1–Q3 report proportional residual allocation (named posterior ÷ 0.91) alongside explicit unallocated bounds so readers see both.",
        ["hub", "nat_unsim", "permissiveness"]
    ),

    # --- 3. SEVEN EVIDENCE CLUSTERS ---
    node(
        "order_ev", "evidence", 340, -170, 27, "1.38× (Theism)", "§§4.1–4.15",
        {"en": "Cosmic Order & Fine-Tuning", "es": "Orden Cósmico y Ajuste Fino", "fr": "Ordre Cosmique & Réglage Fin", "de": "Kosmische Ordnung & Feinabstimmung", "pt": "Ordem Cósmica e Sintonia Fina", "it": "Ordine Cosmico e Fine-Tuning", "zh": "宇宙秩序与精细微调", "ar": "النظام الكوني والضبط الدقيق"},
        {
            "en": "Why does anything exist, why do math-friendly laws hold, and why are constants like vacuum energy (1 in 10^120) life-permitting? Favors purpose at 1.38× after multiverse discounting.",
            "es": "¿Por qué existe algo y por qué las constantes físicas (1 en 10^120) permiten vida? Favorece el propósito en 1.38× tras descontar el multiverso.",
            "fr": "Pourquoi quelque chose existe-t-il et pourquoi les constantes (1 sur 10^120) permettent-elles la vie ? Favorise le dessein à 1,38× après multivers.",
            "de": "Warum existiert überhaupt etwas und warum erlauben Konstanten (1 zu 10^120) Leben? Begünstigt Absicht mit 1,38× nach Multiversum-Abzug.",
            "pt": "Por que algo existe e por que constantes como a energia do vácuo (1 em 10^120) permitem vida? Favorece propósito em 1,38× após multiverso.",
            "it": "Perché esiste qualcosa e perché costanti come l'energia del vuoto (1 su 10^120) permettono la vita? Favorisce lo scopo a 1,38×.",
            "zh": "为什么万物存在、数学定律适用、真空能（10^120分之一）恰恰允许生命？在扣除多重宇宙折扣后，以1.38倍支持有目的创造。",
            "ar": "لماذا يوجد شيء أصلاً، ولماذا تسمح الثوابت الفيزيائية بالحياة؟ يرجح القصد بمعدل 1.38× بعد خصم فرضية الأكوان المتعددة."
        },
        "Table 05 demonstrates multiverse denominator collapse: even a 10% prior on an unguided multiverse compresses a 10^120 fine-tuning factor to ~2:1.",
        ["perfect_theism", "rarity_cascade", "hub"]
    ),
    node(
        "mind_ev", "evidence", 475, -345, 27, "1.60× (Theism) · 1.35× (Russ.)", "§§4.9–4.12",
        {"en": "Consciousness & Reason", "es": "Conciencia y Razón", "fr": "Conscience & Raison", "de": "Bewusstsein & Vernunft", "pt": "Consciência e Razão", "it": "Coscienza e Ragione", "zh": "意识与理性", "ar": "الوعي والعقل"},
        {
            "en": "Why does subjective inner experience exist at all—the Hard Problem of Consciousness? Gives 1.60× to theism, 1.50× to idealism, and 1.35× to Russellian naturalism.",
            "es": "¿Por qué existe la experiencia subjetiva interna (el Problema Difícil)? Otorga 1.60× al teísmo, 1.50× al idealismo y 1.35× al naturalismo russelliano.",
            "fr": "Pourquoi l'expérience subjective existe-t-elle (le Problème Difficile) ? Donne 1,60× au théisme, 1,50× à l'idéalisme et 1,35× au russellianisme.",
            "de": "Warum existiert subjektives Erleben (das harte Problem des Bewusstseins)? Gibt 1,60× für Theismus, 1,50× für Idealismus, 1,35× für Russell.",
            "pt": "Por que existe experiência subjetiva interna (o Problema Difícil)? Dá 1,60× ao teísmo, 1,50× ao idealismo e 1,35× ao naturalismo russelliano.",
            "it": "Perché esiste l'esperienza soggettiva (il Problema Difficile)? Dà 1,60× al teismo, 1,50× all'idealismo e 1,35× al naturalismo russelliano.",
            "zh": "为什么主观内在体验会存在（意识困难问题）？给予有神论1.60倍、唯心论1.50倍、罗素自然主义1.35倍优势。",
            "ar": "لماذا توجد التجربة الذاتية الداخلية (المعضلة الصعبة للوعي)؟ يمنح الألوهية 1.60× والمثالية 1.50× والراسلية 1.35×."
        },
        "One of the two strongest pillars favoring mind-first worldviews (Proposition 1 = 58.99%). Balanced against neural-correlate brain-dependence evidence in Mechanisms.",
        ["perfect_theism", "russellian", "idealism", "ladder"]
    ),
    node(
        "bio_ev", "evidence", 620, -240, 24, "0.82× (Mech.) · h_bio", "§§4.16–4.26",
        {"en": "Abiogenesis & Evolution", "es": "Abiogénesis y Evolución", "fr": "Abiogenèse & Évolution", "de": "Abiogenese & Evolution", "pt": "Abiogênese e Evolução", "it": "Abiogenesi ed Evoluzione", "zh": "生命起源与演化", "ar": "نشأة الحياة والتطور"},
        {
            "en": "Examines origin of life, proton pumps, vision, bacterial flagella, and human genetics. Continuous natural mechanisms favor unguided laws (0.82× on theism), tested via the h_bio split.",
            "es": "Examina el origen de la vida, bombas de protones, visión, flagelos y genética humana. Los mecanismos naturales continuos dan 0.82× al teísmo.",
            "fr": "Examine l'origine de la vie, les pompes à protons, la vision, les flagelles et la génétique humaine (0,82× pour le théisme).",
            "de": "Untersucht Lebensentstehung, Protonenpumpen, Sehen, Flagellen und Humangenetik. Kontinuierliche Mechanismen ergeben 0,82× für Theismus.",
            "pt": "Examina origem da vida, bombas de prótons, visão, flagelos e genética humana. Mecanismos naturais contínuos dão 0,82× ao teísmo.",
            "it": "Esamina origine della vita, pompe protoniche, visione, flagelli e genetica umana. I meccanismi naturali continui danno 0,82× al teismo.",
            "zh": "考察生命起源、质子泵、视觉、细菌鞭毛与人类遗传学。连续的自然机制偏向无引导物理定律（对有神论为0.82倍），并通过h_bio敏感度测试。",
            "ar": "يدرس نشأة الحياة ومضخات البروتون والرؤية والسوط البكتيري والجينات البشرية. الآليات الطبيعية المستمرة تعطي 0.82× للألوهية."
        },
        "Halving the biological penalty (h_bio = 0.5) lifts Q1 from 42.96% to 44.85% and Q2 from 39.76% to 41.75%.",
        ["order_ev", "rarity_cascade", "nat_unsim"]
    ),
    node(
        "suffering_ev", "evidence", 355, -395, 26, "0.50× (Perfect Theism)", "Ch. 8 · §8.5",
        {"en": "Problem of Suffering & Evil", "es": "Problema del Sufrimiento", "fr": "Problème de la Souffrance", "de": "Problem des Leids", "pt": "Problema do Sofrimento", "it": "Problema della Sofferenza", "zh": "苦难与恶的难题", "ar": "مشكلة الشر والمعاناة"},
        {
            "en": "Deep-time evolutionary predation, disease, and innocent agony are the heaviest single weight against an all-good God (0.50× baseline; 0.25–0.35× under the hostile AI panel).",
            "es": "La depredación evolutiva, la enfermedad y el sufrimiento inocente son el mayor peso contra un Dios todo bondad (0.50× en la base).",
            "fr": "La prédation évolutive, la maladie et la souffrance innocente sont le plus lourd argument contre un Dieu parfaitement bon (0,50×).",
            "de": "Evolutionäres Leid, Krankheiten und unschuldiges Leiden sind das schwerste Gegenargument zu einem allgütigen Gott (0,50× Basis).",
            "pt": "Predação evolutiva, doenças e sofrimento inocente são o maior peso contra um Deus perfeitamente bom (0,50× na base).",
            "it": "Predazione evolutiva, malattie e sofferenza innocente sono il peso maggiore contro un Dio perfettamente buono (0,50× nella base).",
            "zh": "漫长演化史中的捕食、疾病与无辜苦难是对全善上帝最沉重的单一反证（基准0.50倍；对抗AI评审组倾向0.25–0.35倍）。",
            "ar": "الافتراس التطوري والأمراض وآلام الأبرياء هي أثقل حجة ضد إله كامل الخير (0.50× في الأساس)."
        },
        "Also engages skeptical theism (Job / al-Khidr, §8.5.5), showing that inscrutable divine motives soften the suffering penalty while simultaneously weakening a priori expectations of revelation.",
        ["perfect_theism", "deism_limited", "hidden_ev"]
    ),
    node(
        "hidden_ev", "evidence", 595, -395, 24, "0.60× (Theism)", "§8.6",
        {"en": "Divine Hiddenness", "es": "Ocultamiento Divino", "fr": "Silence Divin", "de": "Göttliche Verborgenheit", "pt": "Ocultamento Divino", "it": "Nascondimento Divino", "zh": "神圣隐蔽性", "ar": "اختفاء الإله"},
        {
            "en": "Why would a loving God who desires relationship leave millions of honest seekers uncertain? Applies a 0.60× weight against classical personal theism.",
            "es": "¿Por qué un Dios amoroso dejaría en la incertidumbre a millones de buscadores honestos? Aplica un peso de 0.60× contra el teísmo personal.",
            "fr": "Pourquoi un Dieu aimant laisserait-il des millions de chercheurs honnêtes dans le doute ? Poids de 0,60× contre le théisme personnel.",
            "de": "Warum lässt ein liebender Gott Millionen aufrichtiger Suchender im Ungewissen? Gewicht von 0,60× gegen klassischen Theismus.",
            "pt": "Por que um Deus amoroso deixaria milhões de buscadores honestos em dúvida? Aplica peso de 0,60× contra o teísmo pessoal.",
            "it": "Perché un Dio amorevole lascerebbe milioni di cercatori onesti nell'incertezza? Peso di 0,60× contro il teismo personale.",
            "zh": "一位渴望与人建立关系的仁慈上帝为何让无数真诚探索者陷入不确定？对经典人格有神论施加0.60倍权重。",
            "ar": "لماذا يترك إله محب ملايين الباحثين الصادقين في حيرة؟ يطبق وزناً قدره 0.60× ضد الألوهية الشخصية."
        },
        "Explains why Deism (1.00×) and Naturalistic Simulation (1.00×) do not pay a hiddenness penalty, whereas personal revelatory religions do.",
        ["suffering_ev", "perfect_theism", "history_ev"]
    ),
    node(
        "history_ev", "evidence", 655, -110, 24, "Ch. 5–7 · App. D, F, G", "Ch. 5–7",
        {"en": "History, Texts & Miracles", "es": "Historia, Textos y Milagros", "fr": "Histoire, Textes & Miracles", "de": "Geschichte, Texte & Wunder", "pt": "História, Textos e Milagres", "it": "Storia, Testi e Miracoli", "zh": "历史、典籍与神迹", "ar": "التاريخ والنصوص والمعجزات"},
        {
            "en": "Applies identical critical standards to Gospel resurrection traditions, Qur'anic preservation and Q 4:157, Hebrew Bible archaeology, Hindu avataras, Buddhist texts, and physical relics.",
            "es": "Aplica estándares críticos idénticos a los Evangelios, el Corán (Q 4:157), la arqueología bíblica, textos hindúes, budistas y reliquias.",
            "fr": "Applique les mêmes critères critiques aux Évangiles, au Coran (Q 4:157), à l'archéologie biblique, aux textes hindous, bouddhistes et reliques.",
            "de": "Wendet identische historische Maßstäbe auf Evangelien, Koran (Q 4:157), biblische Archäologie, hinduistische/buddhistische Texte und Reliquien an.",
            "pt": "Aplica os mesmos critérios críticos aos Evangelhos, Alcorão (Q 4:157), arqueologia bíblica, textos hindus, budistas e relíquias.",
            "it": "Applica gli stessi criteri critici a Vangeli, Corano (Q 4:157), archeologia biblica, testi indù, buddhisti e reliquie.",
            "zh": "对福音书复活记载、古兰经保存与4:157节、希伯来圣经考古、印度教化身、佛教典籍及圣物施加完全一致的历史批判标准。",
            "ar": "يطبق معايير تاريخية نقدية موحدة على الأناجيل والقرآن وآثار التوراة والنصوص الهندوسية والبوذية والآثار المادية."
        },
        "Includes Appendix D (Shroud of Turin & Eucharistic miracles), Appendix F (books of the Bible), and Appendix G (uniform cross-tradition tests).",
        ["religions", "hidden_ev", "ladder"]
    ),

    # --- 4. RARITY & SIMULATION ---
    node(
        "rarity_cascade", "rarity", 425, 110, 26, "10⁻¹²⁰ to 10⁻¹⁴⁸⁹⁹", "§§4.14–4.15 · Figs 1b–1e",
        {"en": "Human-Scale Odds of Being Alive", "es": "Probabilidades de Estar Vivo", "fr": "Chances d'Exister", "de": "Chancen zu Existieren", "pt": "Chances de Estar Vivo", "it": "Probabilità di Esistere", "zh": "活着的惊人概率尺度", "ar": "احتمالات الوجود البشري"},
        {
            "en": "Visualizes four massive rarity scales (Figures 1b–1e): from 1 in 10^14.6 single birth and 1 in 10^120 vacuum energy to 10^14,899 ten-generation pedigrees—and proves retrospective birth odds cancel to 1.0×.",
            "es": "Visualiza escalas de rareza (Figuras 1b–1e): desde 1 en 10^120 hasta árboles genealógicos de 10^14,899, demostrando que la especificidad retrospectiva se cancela a 1.0×.",
            "fr": "Visualise les échelles de rareté (Figures 1b–1e) : de 1 sur 10^120 aux généalogies 10^14,899, prouvant que la spécificité rétrospective s'annule à 1,0×.",
            "de": "Visualisiert extreme Seltenheitsskalen (Abb. 1b–1e) und beweist, dass sich rückblickende Geburtsspezifität exakt zu 1,0× wegkürzt.",
            "pt": "Visualiza escalas extremas de raridade (Figuras 1b–1e) e prova que a especificidade retrospectiva de nascimento se cancela para 1,0×.",
            "it": "Visualizza scale estreme di rarità (Figure 1b–1e) e dimostra che la specificità retrospettiva della nascita si annulla a 1,0×.",
            "zh": "用四张多面板图（图1b–1e）展示惊人尺度：从10^120分之一的真空能到10^14,899的十代家谱——并证明事后个人出生概率会完全抵消为1.0倍。",
            "ar": "يوضح مقاييس الندرة الهائلة (الأشكال 1b–1e) ويثبت رياضياً أن احتمالات الولادة بأثر رجعي تُلغى إلى 1.0× كدليل."
        },
        "Separates three reference classes: independently specified cosmic preconditions (real evidence, measure-sensitive), planetary/evolutionary filters (many-sites saturation 1 − (1−p)^N), and retrospective personal specificity (cancels cleanly via w_i = 1/K).",
        ["order_ev", "bio_ev", "bostrom"]
    ),
    node(
        "bostrom", "rarity", 565, 250, 26, "Q1 ≠ Q2", "§4.27 · Figs 5–6",
        {"en": "Simulation Hypothesis (§4.27)", "es": "Hipótesis de Simulación", "fr": "Hypothèse de Simulation", "de": "Simulationshypothese", "pt": "Hipótese da Simulação", "it": "Ipotesi della Simulazione", "zh": "模拟假说深度分析", "ar": "فرضية المحاكاة"},
        {
            "en": "Examines Bostrom's trilemma, Descartes' skepticism, computational consciousness, Kipping's Bayesian stack, Margolus–Levitin limits (~10^81 ops/s), and quantum decoherence.",
            "es": "Examina el trilema de Bostrom, Descartes, conciencia computacional, el análisis de Kipping, límites de Margolus–Levitin (~10^81 ops/s) y decoherencia.",
            "fr": "Examine le trilemme de Bostrom, Descartes, la conscience computationnelle, Kipping, la limite de Margolus–Levitin (~10^81 ops/s) et la décohérence.",
            "de": "Untersucht Bostroms Trilemma, Descartes, Rechenbewusstsein, Kippings Analyse, Margolus-Levitin-Grenzen (~10^81 Ops/s) und Dekohärenz.",
            "pt": "Examina o trilema de Bostrom, Descartes, consciência computacional, Kipping, limites de Margolus–Levitin (~10^81 ops/s) e decoerência.",
            "it": "Esamina il trilemma di Bostrom, Cartesio, coscienza computazionale, Kipping, limiti di Margolus–Levitin (~10^81 ops/s) e decoerenza.",
            "zh": "深入探讨博斯特罗姆三难困境、笛卡尔怀疑论、计算意识、基平贝叶斯分析、马格鲁斯-莱维廷上限（约10^81次/秒）与量子退相干。",
            "ar": "يدرس معضلة بوستروم وشك ديكارت والوعي الحاسوبي وتحليل كيبينغ وحدود الحوسبة وفك الترابط الكمومي."
        },
        "Key philosophical discovery: proving our universe is simulated would settle Q1 (intentional local creation) while relocating Q2 (why ultimate base reality exists) up one level.",
        ["sim_branch", "rarity_cascade", "quantum_wall", "bell_test"]
    ),

    # --- 5. MATH STRESS-TESTS & FLIPS ---
    node(
        "equal5", "math", -165, 345, 30, "20.10% vs 33.81% FLIP!", "Abstract · §10.15",
        {"en": "Equal-5 Ranking Reversal", "es": "Inversión de 5 Familias", "fr": "Inversion 5 Familles", "de": "5-Familien-Umkehrung", "pt": "Inversão de 5 Famílias", "it": "Inversione a 5 Famiglie", "zh": "五大宏观家族排名翻转", "ar": "انقلاب الترتيب (5 عائلات)"},
        {
            "en": "The book's clearest result: regrouping starting odds into 5 equal macro-families drops Naturalism from 43.13% to 20.10% while Purposive Reality flips into the lead at 33.81%!",
            "es": "El resultado más claro del libro: agrupar los previos en 5 macro-familias iguales baja el Naturalismo a 20.10% y pone a la Realidad con Propósito al frente con 33.81%.",
            "fr": "Le résultat le plus clair : regrouper les priors en 5 macro-familles égales fait chuter le Naturalisme à 20,10 % et place le Dessein en tête à 33,81 % !",
            "de": "Das klarste Ergebnis: 5 gleich gewichtete Makro-Familien senken den Naturalismus auf 20,10 %, während zweckgerichtete Realität mit 33,81 % die Führung übernimmt!",
            "pt": "O resultado mais claro: agrupar as chances iniciais em 5 macro-famílias iguais derruba o Naturalismo para 20,10% e coloca o Propósito na liderança com 33,81%!",
            "it": "Il risultato più chiaro: raggruppare i prior in 5 macro-famiglie uguali porta il Naturalismo al 20,10% e la Realtà Finalistica in testa al 33,81%!",
            "zh": "全书最清晰的结论：将起始先验重新划分为五大均等宏观家族后，自然主义从43.13%骤降至20.10%，有目的终极实在以33.81%反超登顶！",
            "ar": "أوضح نتيجة في الكتاب: إعادة تقسيم الاحتمالات الأولية إلى 5 عائلات متساوية تخفض الطبيعانية إلى 20.10% وتضع الواقع الهادف في الصدارة بنسبة 33.81%!"
        },
        "Reproducible with one click in the live Worldview Probability Engine! Under Equal-9-Families (which gives Naturalism 3 slots vs 1 for Perfect Theism), Naturalism sits at 32.00% beside Purposive Reality at 30.26%.",
        ["hub", "nat_unsim", "deism_limited", "pareto", "permissiveness"]
    ),
    node(
        "pareto", "math", 0, 445, 25, "0.25 bits · 3 Frontier", "§9.23 · Fig. 7",
        {"en": "Shannon Bit-Scale & Frontier", "es": "Escala de Bits y Frontera", "fr": "Échelle de Bits & Frontière", "de": "Shannon-Bit-Skala", "pt": "Escala de Bits e Fronteira", "it": "Scala di Bit e Frontiera", "zh": "香农比特标尺与帕累托前沿", "ar": "مقياس البت والحد الأمثل"},
        {
            "en": "Converts posteriors into additive Shannon information bits: Naturalism and Purposive Ultimate Reality are separated by just 0.25 bits—a quarter of a coin flip! Only 3 families sit on the baseline frontier.",
            "es": "Convierte probabilidades en bits de Shannon: Naturalismo y Propósito están separados por solo 0.25 bits (un cuarto de moneda). Solo 3 familias están en la frontera.",
            "fr": "Convertit les probabilités en bits de Shannon : Naturalisme et Dessein ne sont séparés que par 0,25 bit (un quart de pile ou face) !",
            "de": "Rechnet Wahrscheinlichkeiten in Shannon-Bits um: Naturalismus und Zweckrealität trennen nur 0,25 Bits — ein Viertel eines Münzwurfs!",
            "pt": "Converte probabilidades em bits de Shannon: Naturalismo e Propósito ficam separados por apenas 0,25 bit — um quarto de cara ou coroa!",
            "it": "Converte le probabilità in bit di Shannon: Naturalismo e Scopo sono separati da soli 0,25 bit — un quarto di lancio di moneta!",
            "zh": "将后验概率转化为可加的香农信息比特：自然主义与有目的终极实在仅相差0.25比特——四分之一次抛硬币的差距！仅三大家族位于基准前沿。",
            "ar": "يحول الاحتمالات إلى بتات معلومات شانون: الفارق بين الطبيعانية والواقع الهادف هو 0.25 بت فقط — ربع رمية عملة!"
        },
        "The 3 baseline frontier families are Perfect Theism, Unsimulated Physicalism, and Russellian Naturalism (noting Perfect Theism's 0.05-bit prior sensitivity). Perfect Theism vs Nicene Christianity is 3.93 bits (~15:1).",
        ["nat_unsim", "russellian", "perfect_theism", "equal5"]
    ),
    node(
        "montecarlo", "math", 175, 345, 27, "200k Draws · ρ = 0.55", "Table 86 · Fig. 8",
        {"en": "100,000-Run Monte Carlo", "es": "Monte Carlo (100,000)", "fr": "Monte-Carlo (100 000)", "de": "100.000er Monte-Carlo", "pt": "Monte Carlo (100.000)", "it": "Monte Carlo (100.000)", "zh": "十万次蒙特卡洛压力测试", "ar": "محاكاة مونت كارلو (100 ألف)"},
        {
            "en": "Runs two 100,000-draw simulations: tight independent draws give 0.000% extreme certainty; realistic correlated draws (rho = 0.55, Figure 8) span 15% to 87% with 2.89% of Q1 draws above 95%.",
            "es": "Dos simulaciones de 100,000 corridas: las independientes estrechas dan 0.000% de certeza extrema; las correlacionadas (rho = 0.55) abarcan del 15% al 87% con 2.89% sobre 95%.",
            "fr": "Deux simulations de 100 000 tirages : indépendantes (0,000 % aux extrêmes) vs corrélées (rho = 0,55, bande 15–87 %, 2,89 % au-dessus de 95 %).",
            "de": "Zwei 100.000er-Simulationen: enge unabhängige Läufe (0,000 % Extreme) vs. korrelierte Läufe (rho = 0,55, Band 15–87 %, 2,89 % über 95 %).",
            "pt": "Duas simulações de 100.000 rodadas: independentes (0,000% extremos) vs correlacionadas (rho = 0,55, faixa 15–87%, 2,89% acima de 95%).",
            "it": "Due simulazioni da 100.000 iterazioni: indipendenti (0,000% estremi) vs correlate (rho = 0,55, fascia 15–87%, 2,89% sopra il 95%).",
            "zh": "运行两组十万次模拟：紧凑独立抽样在极端区间为0.000%；现实相关抽样（ρ=0.55，见图8）跨度达15%–87%，其中2.89%的Q1抽样超过95%。",
            "ar": "يجري محاكاتين من 100 ألف سحب: السحوبات المستقلة تعطي 0.000% تطرفاً، بينما المترابطة (ρ=0.55) تمتد من 15% إلى 87% مع 2.89% فوق 95%."
        },
        "To push Q1–Q3 above 95% from the baseline requires an additional independent Bayes factor of 22×–29×; pushing below 5% requires 12.5×–16.4× against.",
        ["equal5", "pareto", "permissiveness", "wagers"]
    ),
    node(
        "wagers", "math", 275, 455, 22, "Pascal + Anti-Basilisk", "§10.16 · §11.10",
        {"en": "Logic Proofs & Wagers", "es": "Pruebas Lógicas y Apuestas", "fr": "Preuves & Paris", "de": "Logikbeweise & Wetten", "pt": "Provas Lógicas e Apostas", "it": "Prove Logiche e Scommesse", "zh": "演绎证明与帕斯卡赌注", "ar": "البراهين المنطقية والرهانات"},
        {
            "en": "Audits §11.10 and Gödel's S5 modal proof, explains why Many-Gods breaks Pascal's Wager into infinity-minus-infinity, and includes a calm optional note on Roko's Basilisk (canceled by Anti-Basilisk symmetry).",
            "es": "Audita §11.10 y la prueba de Gödel, explica por qué Muchos Dioses rompe la Apuesta de Pascal, e incluye una nota opcional sobre el Basilisco de Roko (cancelado por el Anti-Basilisco).",
            "fr": "Audite §11.10 et la preuve de Gödel, montre comment les Dieux Multiples neutralisent le Pari de Pascal, avec une note calme sur le Basilic de Roko (annulé par l'Anti-Basilic).",
            "de": "Prüft §11.10 und Gödels S5-Beweis, erklärt den Viele-Götter-Einwand gegen Pascals Wette und enthält eine optionale Notiz zu Rokos Basilisk (durch Anti-Basilisk neutralisiert).",
            "pt": "Audita §11.10 e a prova de Gödel, explica a objeção dos Muitos Deuses à Aposta de Pascal, e traz uma nota calma opcional sobre o Basilisco de Roko (cancelado pelo Anti-Basilisco).",
            "it": "Verifica §11.10 e la prova di Gödel, spiega l'obiezione dei Molti Dèi alla Scommessa di Pascal, con una nota opzionale sul Basilisco di Roko (annullato dall'Anti-Basilisco).",
            "zh": "审查§11.10与哥德尔S5模态证明，解释多神异议如何使帕斯卡赌注陷入无穷减无穷，并附有关于罗科蛇怪的冷静可选注释（被反蛇怪对称性完全抵消）。",
            "ar": "يدقق برهان §11.10 وبرهان غودل، ويشرح اعتراض تعدد الآلهة على رهان باسكال، مع ملاحظة اختيارية هادئة حول باسيليسك روكو."
        },
        "Interactive Deductive Logic Auditor in Tab 8 of the engine lets readers toggle every premise of §11.10 and Gödel's S5 proof (Benzmüller & Woltzenlogel Paleo 2014).",
        ["montecarlo", "hub"]
    ),

    # --- 6. BONUS QUANTUM DEMO (STRICTLY EXTRA) ---
    node(
        "quantum_wall", "quantum", -465, 165, 24, "N=24: 256 MB · N=262/266", "App. I.4 · Table 88 (Extra)",
        {"en": "Dense 2^N Statevector Wall", "es": "Muro 2^N (Extra)", "fr": "Mur 2^N (Extra)", "de": "2^N-Speicherwand (Extra)", "pt": "Muro 2^N (Extra)", "it": "Muro 2^N (Extra)", "zh": "2^N 稠密态矢量内存墙（彩蛋）", "ar": "جدار الذاكرة 2^N (إضافي)"},
        {
            "en": "Strictly optional bonus demo (outside Chapter 9): times a dense full-statevector quantum array from 4 to 24 qubits (256 MB, 578 ms). Calculated bytes pass 10^80 at 262 qubits; amplitudes at 266.",
            "es": "Demo extra opcional (fuera del Cap. 9): mide tiempos de un vector denso hasta 24 cúbits (256 MB). Los bytes superan 10^80 en 262 cúbits; las amplitudes en 266.",
            "fr": "Démo bonus optionnelle (hors chap. 9) : chronomètre un vecteur d'état dense jusqu'à 24 qubits (256 Mo). Les octets dépassent 10^80 à 262 qubits ; les amplitudes à 266.",
            "de": "Optionales Bonus-Demo (nicht in Kap. 9): misst dichten Zustandsvektor bis 24 Qubits (256 MB). Bytes überschreiten 10^80 bei 262 Qubits, Amplituden bei 266.",
            "pt": "Demo bônus opcional (fora do Cap. 9): cronometra vetor denso até 24 qubits (256 MB). Bytes passam de 10^80 em 262 qubits; amplitudes em 266.",
            "it": "Demo bonus opzionale (fuori dal Cap. 9): cronometra un vettore denso fino a 24 qubit (256 MB). I byte superano 10^80 a 262 qubit; le ampiezze a 266.",
            "zh": "纯属有趣的附加演示（不计入第9章）：在个人电脑上测试4至24量子比特稠密态矢量（256MB，578毫秒）。字节数在262比特超过10^80，振幅数在266比特超过。",
            "ar": "عرض إضافي اختياري للمتعة فقط (خارج الفصل 9): يقيس زمن متجه حالة كثيف حتى 24 كيوبت (256 ميجابايت)، وتجاوز 10^80 بايت عند 262 كيوبت."
        },
        "Honest caveat included: the GHZ state itself has only two nonzero amplitudes, so Table 88 illustrates the memory cost of general dense full-statevector simulation—not a universal lower bound on every quantum algorithm.",
        ["sim_branch", "bostrom", "bell_test"]
    ),
    node(
        "bell_test", "quantum", -595, 290, 23, "S = 2.825 > 2.000", "App. I.4 · Fig. 9 (Extra)",
        {"en": "100k-Shot CHSH Bell Test", "es": "Test de Bell CHSH (Extra)", "fr": "Test de Bell CHSH (Extra)", "de": "CHSH-Bell-Test (Extra)", "pt": "Teste de Bell CHSH (Extra)", "it": "Test di Bell CHSH (Extra)", "zh": "十万次贝尔不等式检验（彩蛋）", "ar": "اختبار بيل CHSH (إضافي)"},
        {
            "en": "Genuine 2-qubit unitary tensor-product simulation scoring S = 2.825 (matching quantum theory's 2.828 and beating the 2.000 local limit). Rules out purely local hidden-variable rules, though a centralized simulator could still beat 2.0.",
            "es": "Simulación unitaria genuina de 2 cúbits que logra S = 2.825 (superando el límite local 2.000). Descarta reglas puramente locales, aunque un simulador global podría superarlo.",
            "fr": "Simulation unitaire à 2 qubits obtenant S = 2,825 (au-dessus de la limite locale 2,000). Exclut les règles purement locales, mais pas un simulateur centralisé.",
            "de": "Echte 2-Qubit-Simulation mit S = 2,825 (über dem lokalen Limit 2,000). Schließt rein lokale Regeln aus, aber keinen zentralen Simulator mit globalem Speicher.",
            "pt": "Simulação unitária genuína de 2 qubits atingindo S = 2,825 (acima do limite local 2,000). Descarta regras puramente locais, mas não um simulador centralizado.",
            "it": "Simulazione unitaria a 2 qubit con S = 2,825 (sopra il limite locale 2,000). Esclude regole puramente locali, ma non un simulatore centralizzato.",
            "zh": "真正的双量子比特幺正张量积模拟，得分S=2.825（吻合量子理论2.828，远超局域隐变量上限2.000）。排除纯局域独立更新规则，但集中式全局模拟器仍可超越2.0。",
            "ar": "محاكاة حقيقية لكيوبتين تحقق S = 2.825 متجاوزة الحد المحلي 2.000. تستبعد القواعد المحلية البحتة دون استبعاد محاكٍ مركزي."
        },
        "Cites Bell (1964), Clauser–Horne–Shimony–Holt (1969), Tsirelson (1980), and Greenberger–Horne–Zeilinger (1989). Strictly an optional extra illustration.",
        ["quantum_wall", "bostrom"]
    ),

    # --- 7. FAIRNESS, AI AUDIT & EPISTEMIC PEACE ---
    node(
        "authorship", "meta", -175, -420, 23, "Jack Broda + 3 AI Models", "p. 3 · §1.8",
        {"en": "Candid Standpoint & AI Credits", "es": "Transparencia y Créditos IA", "fr": "Transparence & Crédits IA", "de": "Offenlegung & KI-Credits", "pt": "Transparência e Créditos IA", "it": "Trasparenza e Crediti IA", "zh": "坦诚立场与AI协作署名", "ar": "الشفافية وإسناد الذكاء الاصطناعي"},
        {
            "en": "Jack Broda discloses openly that he is not an academic expert—just a curious Catholic Christian exploring consciousness—and credits ChatGPT 6.3 Astra, Claude Opus 5.5, and Gemini 4 Neon transparently.",
            "es": "Jack Broda declara abiertamente que no es experto académico, sino un católico curioso explorando la conciencia, y da crédito transparente a los tres modelos de IA.",
            "fr": "Jack Broda déclare ouvertement qu'il n'est pas un expert académique, mais un catholique curieux explorant la conscience, en créditant les trois modèles d'IA.",
            "de": "Jack Broda legt offen, dass er kein akademischer Experte, sondern ein neugieriger Katholik ist, und nennt alle drei KI-Modelle transparent.",
            "pt": "Jack Broda declara abertamente que não é especialista acadêmico, mas um católico curioso explorando a consciência, creditando os três modelos de IA.",
            "it": "Jack Broda dichiara apertamente di non essere un esperto accademico, ma un cattolico curioso che esplora la coscienza, accreditando i tre modelli di IA.",
            "zh": "作者杰克·布罗达坦诚自己并非专业学者，只是一位探索意识的普通天主教徒，并透明署名ChatGPT 6.3 Astra、Claude Opus 5.5与Gemini 4 Neon的分工。",
            "ar": "يصرح جاك برودا بشفافية أنه ليس خبيراً أكاديمياً بل باحث فضولي كاثوليكي يستكشف الوعي، مع إسناد واضح لنماذج الذكاء الاصطناعي الثلاثة."
        },
        "Personal faith is never used as an evidential premise; applied neutrally, the baseline public-evidence model places philosophical naturalism ahead of Nicene Christianity, illustrating that the author's faith did not dictate the outcome.",
        ["ai_panel", "permissiveness"]
    ),
    node(
        "ai_panel", "meta", 175, -420, 23, "9 Bugs Fixed · Table 84", "App. H.10",
        {"en": "Round 3 Adversarial AI Audit", "es": "Auditoría IA Adversarial", "fr": "Audit IA Adversarial", "de": "Runde-3 KI-Audit", "pt": "Auditoria IA Adversarial", "it": "Audit IA Avversariale", "zh": "第三轮对抗性AI评审", "ar": "التدقيق الخصومي للذكاء الاصطناعي"},
        {
            "en": "Three AI reviewer personas audited the PDF and code, catching 9 objective bugs (all fixed) and publishing an independent recalculation (Table 84) that shifts results by 5–10 points.",
            "es": "Tres revisores IA auditaron el PDF y el código, corrigiendo 9 errores objetivos y publicando un recálculo independiente (Tabla 84).",
            "fr": "Trois personas d'IA ont audité le PDF et le code, corrigeant 9 erreurs objectives et publiant un recalcul indépendant (Tableau 84).",
            "de": "Drei KI-Gutachter-Personas prüften PDF und Code, behoben 9 objektive Fehler und veröffentlichten eine eigene Neuberechnung (Tabelle 84).",
            "pt": "Três personas de IA auditaram o PDF e o código, corrigindo 9 erros objetivos e publicando um recálculo independente (Tabela 84).",
            "it": "Tre revisori IA hanno verificato PDF e codice, correggendo 9 errori oggettivi e pubblicando un ricalcolo indipendente (Tabella 84).",
            "zh": "三位扮演不同学科专家的对抗性AI评审审查了PDF与代码，修正全部9项客观错误，并在表84保留了独立重算结果（偏移5–10个百分点）。",
            "ar": "قامت ثلاث شخصيات ذكاء اصطناعي بتدقيق الكتاب والكود، فأصلحت 9 أخطاء موضوعية ونشرت إعادة حساب مستقلة في الجدول 84."
        },
        "Automated forensic audit (audit_manuscript.py) verifies 0 XML errors, 0 duplicate headings, 0 duplicate table numbers across all 95 tables, and all 38 new verified references.",
        ["authorship", "permissiveness", "hub"]
    ),
    node(
        "permissiveness", "meta", 0, -310, 28, "Epistemic Humility", "Ch. 11 · Verdict",
        {"en": "The Peace-Bringing Verdict", "es": "Veredicto de Humildad", "fr": "Verdict d'Humilité", "de": "Ergebnis: Demut", "pt": "Veredito de Humildade", "it": "Verdetto di Umiltà", "zh": "带来和平的终极结论", "ar": "الخلاصة: التواضع المعرفي"},
        {
            "en": "Because the gap is 0.25 bits and fair prior regrouping flips the winner, serious people on multiple sides are genuinely rational. The deepest lesson is intellectual humility and mutual respect.",
            "es": "Dado que la brecha es de 0.25 bits y reagrupar previos invierte al ganador, personas serias en varios bandos son genuinamente racionales. La lección profunda es humildad y respeto.",
            "fr": "Puisque l'écart est de 0,25 bit et que le regroupement inverse le gagnant, des esprits sérieux de plusieurs camps sont rationnels. La leçon est l'humilité intellectuelle.",
            "de": "Da der Abstand nur 0,25 Bits beträgt und faire Neugruppierung den Sieger dreht, sind ernsthafte Denker auf mehreren Seiten rational. Die tiefste Lehre ist Bescheidenheit.",
            "pt": "Como a diferença é de 0,25 bit e o reagrupamento inverte o líder, pensadores sérios em vários lados são racionalmente legítimos. A lição maior é humildade e respeito.",
            "it": "Poiché il divario è di 0,25 bit e il raggruppamento inverte il vincitore, persone serie su più fronti sono razionali. La lezione profonda è umiltà e rispetto reciproco.",
            "zh": "因为差距仅有0.25比特且公平重分组会翻转胜负，各方严肃思考者都具有真正的理性。最深刻的启示是理智的谦卑与彼此尊重。",
            "ar": "لأن الفارق هو 0.25 بت فقط وإعادة التجميع تقلب الصدارة، فإن المفكرين الجادين على عدة جوانب عقلانيون حقاً. الدرس الأعمق هو التواضع الفكري والاحترام المتبادل."
        },
        "Known in philosophy as epistemic permissiveness: when the ultimate questions are this deep and the public evidence is this closely balanced, more than one major worldview is rationally defensible.",
        ["hub", "equal5", "montecarlo", "authorship", "ai_panel", "unconceived"]
    ),
]

data = {
    "meta": {
        "title": "Weighing Worldviews — Interactive Visual Atlas",
        "edition": "Eleventh Revision (December 2026)",
        "author": "Jack Broda",
    },
    "languages": LANGUAGES,
    "groups": GROUPS,
    "nodes": NODES,
}

out_path = os.path.join(BASE_DIR, "nodes.json")
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)
print(f"Wrote {out_path} ({len(NODES)} nodes, {len(GROUPS)} groups, {len(LANGUAGES)} languages)")
