import os
import sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

def build_enhanced_deck(output_path, assets_dir):
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    blank_layout = prs.slide_layouts[6]

    bg_title_path = os.path.join(assets_dir, "bg_title.png")
    bg_content_path = os.path.join(assets_dir, "bg_content.png")

    # Brand Colors
    C_GOLD = RGBColor(214, 168, 95)       # #D6A85F Logistra Gold
    C_GOLD_LIGHT = RGBColor(245, 215, 160)
    C_GOLD_DARK = RGBColor(163, 119, 54)
    C_WHITE = RGBColor(255, 255, 255)
    C_CARD_BG = RGBColor(26, 36, 56)      # #1A2438 Modern Dark Slate
    C_CARD_BG_ALT = RGBColor(20, 28, 44)  # #141C2C
    C_CARD_BORDER = RGBColor(46, 60, 84)  # #2E3C54
    C_TEXT_MUTED = RGBColor(148, 163, 184)# #94A3B8 Slate 400
    C_TEXT_LIGHT = RGBColor(226, 232, 240)# #E2E8F0 Slate 200
    C_DANGER = RGBColor(239, 68, 68)      # #EF4444 Red 500
    C_DANGER_BG = RGBColor(45, 20, 25)    # Dark red tint
    C_SUCCESS = RGBColor(34, 197, 94)     # #22C55E Green 500
    C_SUCCESS_BG = RGBColor(18, 42, 30)   # Dark green tint
    C_INFO = RGBColor(56, 189, 248)       # #38BDF8 Sky 400
    C_PURPLE = RGBColor(168, 85, 247)     # #A855F7 Purple 500
    C_AMBER = RGBColor(245, 158, 11)      # #F59E0B Amber 500

    def apply_background(slide, is_title=False):
        bg_img = bg_title_path if is_title else bg_content_path
        if os.path.exists(bg_img):
            slide.shapes.add_picture(bg_img, Inches(0), Inches(0), Inches(13.333), Inches(7.5))

    def add_card(slide, left, top, width, height, bg_color=C_CARD_BG, border_color=C_CARD_BORDER, top_accent=None, left_accent=None):
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        card.fill.solid()
        card.fill.fore_color.rgb = bg_color
        card.line.color.rgb = border_color
        card.line.width = Pt(1.2)

        # Top accent color bar
        if top_accent:
            accent_bar = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left + Inches(0.08), top + Inches(0.03), width - Inches(0.16), Inches(0.06))
            accent_bar.fill.solid()
            accent_bar.fill.fore_color.rgb = top_accent
            accent_bar.line.fill.background()

        # Left accent color tab
        if left_accent:
            left_bar = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left + Inches(0.03), top + Inches(0.12), Inches(0.08), height - Inches(0.24))
            left_bar.fill.solid()
            left_bar.fill.fore_color.rgb = left_accent
            left_bar.line.fill.background()

        return card

    def add_pill(slide, left, top, width, height, text, bg_color=C_CARD_BG_ALT, text_color=C_GOLD, border_color=C_GOLD):
        pill = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        pill.fill.solid()
        pill.fill.fore_color.rgb = bg_color
        pill.line.color.rgb = border_color
        pill.line.width = Pt(1.0)
        tf = pill.text_frame
        tf.word_wrap = False
        p = tf.paragraphs[0]
        p.text = text
        p.alignment = PP_ALIGN.CENTER
        p.font.size = Pt(9.5)
        p.font.bold = True
        p.font.color.rgb = text_color
        return pill

    def add_header(slide, tag_text, title_text, subtitle_text=None, slide_num=None):
        # Category Tag Pill
        add_pill(slide, Inches(0.8), Inches(0.38), Inches(2.2), Inches(0.28), tag_text.upper(), bg_color=RGBColor(30, 41, 65), text_color=C_GOLD, border_color=C_GOLD)

        # Slide Number Badge
        if slide_num:
            num_pill = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(11.833), Inches(0.38), Inches(0.7), Inches(0.28))
            num_pill.fill.solid()
            num_pill.fill.fore_color.rgb = RGBColor(20, 28, 44)
            num_pill.line.color.rgb = C_CARD_BORDER
            tf_num = num_pill.text_frame
            p_n = tf_num.paragraphs[0]
            p_n.text = f"{slide_num:02d}/12"
            p_n.alignment = PP_ALIGN.CENTER
            p_n.font.size = Pt(9)
            p_n.font.bold = True
            p_n.font.color.rgb = C_TEXT_MUTED

        # Main Title
        title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.72), Inches(11.0), Inches(0.55))
        tf_t = title_box.text_frame
        tf_t.word_wrap = True
        p_t = tf_t.paragraphs[0]
        p_t.text = title_text
        p_t.font.size = Pt(23)
        p_t.font.bold = True
        p_t.font.color.rgb = C_WHITE

        # Subtitle
        if subtitle_text:
            sub_box = slide.shapes.add_textbox(Inches(0.8), Inches(1.22), Inches(11.5), Inches(0.35))
            tf_s = sub_box.text_frame
            tf_s.word_wrap = True
            p_s = tf_s.paragraphs[0]
            p_s.text = subtitle_text
            p_s.font.size = Pt(11.5)
            p_s.font.color.rgb = C_TEXT_MUTED

        # Standard Footer
        foot_box = slide.shapes.add_textbox(Inches(0.8), Inches(7.05), Inches(11.733), Inches(0.35))
        tf_f = foot_box.text_frame
        p_f = tf_f.paragraphs[0]
        p_f.text = "LOGISTRA Platform  |  Multi-Warehouse Inventory Control & Stock Reconciliation System  |  Enterprise Problem Analysis"
        p_f.font.size = Pt(8.5)
        p_f.font.color.rgb = C_TEXT_MUTED

    # =========================================================================
    # SLIDE 1: Title Slide (Enhanced Hero Design)
    # =========================================================================
    s1 = prs.slides.add_slide(blank_layout)
    apply_background(s1, is_title=True)

    # Top Brand Chip
    add_pill(s1, Inches(1.2), Inches(1.3), Inches(3.2), Inches(0.35), "ENTERPRISE SUPPLY CHAIN SUITE", bg_color=RGBColor(30, 42, 68), text_color=C_GOLD, border_color=C_GOLD)

    # Hero Title Box
    tb_title = s1.shapes.add_textbox(Inches(1.2), Inches(1.85), Inches(11.0), Inches(3.5))
    tf_title = tb_title.text_frame
    tf_title.word_wrap = True

    p0 = tf_title.paragraphs[0]
    p0.text = "LOGISTRA"
    p0.font.size = Pt(50)
    p0.font.bold = True
    p0.font.color.rgb = C_GOLD

    p1 = tf_title.add_paragraph()
    p1.text = "Multi-Warehouse Inventory Control &\nPhysical Stock Reconciliation Platform"
    p1.font.size = Pt(32)
    p1.font.bold = True
    p1.font.color.rgb = C_WHITE

    p2 = tf_title.add_paragraph()
    p2.text = "Comprehensive Problem Analysis, Architectural Root Causes & Modern Solution Blueprint"
    p2.font.size = Pt(15)
    p2.font.color.rgb = C_TEXT_MUTED

    # 3 Summary Feature Pills along bottom
    features = [
        ("CROSS-FACILITY VISIBILITY", "Unified inventory view across all regional distribution hubs"),
        ("IN-TRANSIT CUSTODY", "Zero blind-spot two-phase inter-warehouse transfer handshakes"),
        ("AUTOMATED RECONCILIATION", "Guided cycle counting with cryptographic audit adjustment log")
    ]
    card_w = Inches(3.64)
    for i, (title, desc) in enumerate(features):
        cx = Inches(1.2 + i * 3.9)
        add_card(s1, cx, Inches(5.6), Inches(3.6), Inches(1.2), bg_color=RGBColor(18, 25, 42), border_color=C_CARD_BORDER, top_accent=C_GOLD)
        tb_f = s1.shapes.add_textbox(cx + Inches(0.15), Inches(5.65), Inches(3.3), Inches(1.0))
        tf_f = tb_f.text_frame
        tf_f.word_wrap = True
        pf_t = tf_f.paragraphs[0]
        pf_t.text = title
        pf_t.font.size = Pt(10.5)
        pf_t.font.bold = True
        pf_t.font.color.rgb = C_GOLD
        pf_d = tf_f.add_paragraph()
        pf_d.text = desc
        pf_d.font.size = Pt(9)
        pf_d.font.color.rgb = C_TEXT_LIGHT

    # =========================================================================
    # SLIDE 2: Executive Summary & Problem Metrics
    # =========================================================================
    s2 = prs.slides.add_slide(blank_layout)
    apply_background(s2)
    add_header(s2, "Executive Problem Statement", "The Distributed Inventory Reality: Fragmented, Blind & Inaccurate", "Why multi-facility distribution networks bleed capital, encounter stockouts, and lose customer trust", 2)

    # 3 Stat Cards across top with visual accent borders
    stats = [
        ("8% – 15%", "Stock Discrepancy Rate", "Variance between central ERP records and physical warehouse shelf counts.", C_DANGER, C_DANGER),
        ("72+ Hours", "Reconciliation Latency", "Lag between physical error occurrence and ledger balance adjustment.", C_AMBER, C_AMBER),
        ("24% Buffer", "Capital Lock-in", "Excess safety stock held across hubs to prevent stockouts caused by bad data.", C_INFO, C_INFO)
    ]
    card_w = Inches(3.64)
    for i, (val, title, desc, color, top_col) in enumerate(stats):
        cx = Inches(0.8 + i * 4.04)
        add_card(s2, cx, Inches(1.65), card_w, Inches(1.85), top_accent=top_col)
        tb = s2.shapes.add_textbox(cx + Inches(0.2), Inches(1.75), card_w - Inches(0.4), Inches(1.65))
        tf = tb.text_frame
        tf.word_wrap = True
        p_val = tf.paragraphs[0]
        p_val.text = val
        p_val.font.size = Pt(30)
        p_val.font.bold = True
        p_val.font.color.rgb = color
        
        p_t = tf.add_paragraph()
        p_t.text = title
        p_t.font.size = Pt(12.5)
        p_t.font.bold = True
        p_t.font.color.rgb = C_WHITE
        
        p_d = tf.add_paragraph()
        p_d.text = desc
        p_d.font.size = Pt(9.5)
        p_d.font.color.rgb = C_TEXT_MUTED

    # Bottom Core Problem Analysis Card
    add_card(s2, Inches(0.8), Inches(3.75), Inches(11.733), Inches(3.1), top_accent=C_GOLD)
    tb_bot = s2.shapes.add_textbox(Inches(1.05), Inches(3.88), Inches(11.2), Inches(2.85))
    tf_bot = tb_bot.text_frame
    tf_bot.word_wrap = True
    
    p = tf_bot.paragraphs[0]
    p.text = "FOUR SYSTEMIC BREAKDOWNS IN TRADITIONAL SUPPLY CHAIN NETWORKS"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = C_GOLD

    points = [
        ("Siloed Regional Node Visibility", "Warehouses operate on localized spreadsheets or batch-synced databases, blinding central operations to real-time regional stock levels."),
        ("The 'Ghost Stock' Paradox", "The digital ledger reflects 1,000 units on hand; physical shelf holds only 970 units. The 30 missing units trigger downstream order cancellations during pick-and-pack."),
        ("The In-Transit Custody Black Hole", "When Hub A dispatches inventory to Hub B, goods disappear into an untracked void. Neither location holds accountability during transit, exposing shipments to unverified losses."),
        ("Disruptive & Antiquated Audits", "Cycle counts currently force facility shutdowns, clipboards, and unverified manager overrides, destroying compliance and audit trails.")
    ]
    for bold_txt, norm_txt in points:
        pt = tf_bot.add_paragraph()
        pt.font.size = Pt(10.5)
        r1 = pt.add_run()
        r1.text = "▲  " + bold_txt + ": "
        r1.font.bold = True
        r1.font.color.rgb = C_TEXT_LIGHT
        r2 = pt.add_run()
        r2.text = norm_txt
        r2.font.color.rgb = C_TEXT_MUTED

    # =========================================================================
    # SLIDE 3: The 5 Core Structural Failures
    # =========================================================================
    s3 = prs.slides.add_slide(blank_layout)
    apply_background(s3)
    add_header(s3, "Domain Analysis", "The 5 Structural Failures of Traditional Inventory Control", "Deconstructing operational breakdowns across the five critical logistics milestones", 3)

    dims = [
        ("01", "DATA SILOS & DISCONNECTED HUBS",
         "Independent databases per warehouse lead to zero cross-facility stock visibility.",
         "Central sales accepts orders in distant warehouses while nearby regional hubs sit on idle inventory.",
         C_GOLD),
        
        ("02", "PHANTOM STOCK & SHRINKAGE",
         "Physical shelf reality deviates from the digital ledger due to damage, theft, and batch confusion.",
         "ERP reflects inflated available stock, causing sudden fulfillment failure during pick-and-pack.",
         C_DANGER),

        ("03", "IN-TRANSIT BLACK HOLES",
         "Absence of two-phase digital handshakes and real-time telematics during inter-warehouse transfers.",
         "Stock dispatched from Hub A vanishes from the ledger before Hub B verifies receipt, losing custody.",
         C_AMBER),

        ("04", "RECONCILIATION FRICTION",
         "Auditing is performed periodically with paper sheets instead of continuous guided cycle counts.",
         "Variance detection takes days; managers approve blind adjustments without root-cause investigation.",
         C_PURPLE),

        ("05", "OVER-ALLOCATION & RACE CONDITIONS",
         "Monolithic architectures lock tables during concurrent checkouts or double-commit inventory.",
         "The same inventory lot is promised simultaneously across B2B, retail, and eCommerce channels.",
         C_INFO)
    ]

    card_positions = [
        (Inches(0.8), Inches(1.65), Inches(5.7), Inches(2.45)),
        (Inches(6.8), Inches(1.65), Inches(5.733), Inches(2.45)),
        (Inches(0.8), Inches(4.3), Inches(3.68), Inches(2.55)),
        (Inches(4.82), Inches(4.3), Inches(3.68), Inches(2.55)),
        (Inches(8.84), Inches(4.3), Inches(3.68), Inches(2.55)),
    ]

    for (num, title, desc, impact, color), (x, y, w, h) in zip(dims, card_positions):
        add_card(s3, x, y, w, h, top_accent=color)
        tb = s3.shapes.add_textbox(x + Inches(0.2), y + Inches(0.12), w - Inches(0.4), h - Inches(0.25))
        tf = tb.text_frame
        tf.word_wrap = True
        
        pt = tf.paragraphs[0]
        pt.text = f"[{num}]  {title}"
        pt.font.size = Pt(11.5)
        pt.font.bold = True
        pt.font.color.rgb = color

        pd = tf.add_paragraph()
        pd.text = desc
        pd.font.size = Pt(10)
        pd.font.color.rgb = C_TEXT_LIGHT

        pi = tf.add_paragraph()
        run1 = pi.add_run()
        run1.text = "Operational Impact: "
        run1.font.bold = True
        run1.font.color.rgb = C_DANGER
        run2 = pi.add_run()
        run2.text = impact
        run2.font.color.rgb = C_TEXT_MUTED
        pi.font.size = Pt(9.5)

    # =========================================================================
    # SLIDE 4: Root Cause Analysis (Ishikawa / Fishbone)
    # =========================================================================
    s4 = prs.slides.add_slide(blank_layout)
    apply_background(s4)
    add_header(s4, "Root Cause Analysis", "Fishbone Decomposition: Why Discrepancies Compound", "Systemic root cause categorization across Workforce, Process, Technology, and Governance", 4)

    pillars = [
        ("PEOPLE & WORKFORCE", C_GOLD, [
            ("Manual Data Entry", "Staff transcribe serials and quantities into clipboards or spreadsheets."),
            ("Decentralized Culture", "Hub managers optimize local quotas instead of network-wide accuracy."),
            ("Staff Turnover Lag", "High turnover results in inconsistent barcode scanning and bin misplacements.")
        ]),
        ("OPERATIONAL PROCESS", C_AMBER, [
            ("Periodic vs Continuous", "Annual full-shutdown counts fail to capture daily incremental drift."),
            ("No Custody Handshake", "Drivers sign physical paper manifests without item-level verification."),
            ("Unregulated Write-Offs", "Damaged units are silently discarded without logging formal variance tickets.")
        ]),
        ("TECHNOLOGY STACK", C_INFO, [
            ("Monolithic DB Contention", "Shared databases lock up under concurrent multi-hub reservation queries."),
            ("Batch 24h Synchronization", "Legacy ERPs sync once daily at midnight, creating 24-hour data blind spots."),
            ("Missing Saga Orchestration", "Transfers lack compensating transactions; failures leave ledger half-updated.")
        ]),
        ("GOVERNANCE & AUDIT", C_PURPLE, [
            ("No Immutable Logs", "Adjustments overwrite existing records without historical cryptographic trails."),
            ("Missing RBAC Controls", "Warehouse operators possess permissions to arbitrarily overwrite stock counts."),
            ("No Variance Thresholds", "Cumulative minor variances go unnoticed until total stockouts occur.")
        ])
    ]

    card_w = Inches(2.78)
    for i, (cat, color, items) in enumerate(pillars):
        cx = Inches(0.8 + i * 2.98)
        add_card(s4, cx, Inches(1.65), card_w, Inches(5.2), top_accent=color)
        tb = s4.shapes.add_textbox(cx + Inches(0.18), Inches(1.8), card_w - Inches(0.36), Inches(4.9))
        tf = tb.text_frame
        tf.word_wrap = True
        
        p_cat = tf.paragraphs[0]
        p_cat.text = cat
        p_cat.font.size = Pt(11.5)
        p_cat.font.bold = True
        p_cat.font.color.rgb = color

        for bold_t, norm_t in items:
            pt = tf.add_paragraph()
            pt.font.size = Pt(9.5)
            r1 = pt.add_run()
            r1.text = "▸ " + bold_t + "\n"
            r1.font.bold = True
            r1.font.color.rgb = C_TEXT_LIGHT
            r2 = pt.add_run()
            r2.text = norm_t
            r2.font.color.rgb = C_TEXT_MUTED

    # =========================================================================
    # SLIDE 5: Deep Dive: Stock Reconciliation Dilemma (Interactive Widget)
    # =========================================================================
    s5 = prs.slides.add_slide(blank_layout)
    apply_background(s5)
    add_header(s5, "Deep Dive: Reconciliation", "System Stock vs. Physical Reality: The Core Discrepancy Cycle", "Visual dissection of physical count variance, automated alerts, and cryptographic adjustments", 5)

    # Left: The Discrepancy Simulator Box
    add_card(s5, Inches(0.8), Inches(1.65), Inches(5.6), Inches(5.2), top_accent=C_DANGER)
    tb_sim = s5.shapes.add_textbox(Inches(1.05), Inches(1.8), Inches(5.1), Inches(4.9))
    tf_sim = tb_sim.text_frame
    tf_sim.word_wrap = True

    p = tf_sim.paragraphs[0]
    p.text = "ANATOMY OF A RECONCILIATION EVENT"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = C_GOLD

    p_sku = tf_sim.add_paragraph()
    p_sku.text = "SKU: LGT-1994 (Industrial IoT Sensor Module)  |  Bin: WH-CENTRAL / A-14"
    p_sku.font.size = Pt(9.5)
    p_sku.font.color.rgb = C_TEXT_MUTED

    # Mini metric comparisons inside the card
    reconcile_boxes = [
        ("1. SYSTEM STOCK RECORD", "1,000 Units", C_TEXT_LIGHT, "ERP balance based on historic POs and supplier invoices"),
        ("2. PHYSICAL CYCLE COUNT", "970 Units", C_DANGER, "Handheld terminal barcode scan of physical shelf"),
        ("3. VARIANCE DETECTED", "-30 Units (SHORTAGE -3.0%)", C_DANGER, "Breaches 1.5% auto-tolerance threshold; locks SKU picking"),
        ("4. APPROVED ADJUSTMENT", "Logged & Signed", C_SUCCESS, "Warehouse Manager review confirms 18 damaged, 12 misplaced")
    ]
    for b_title, b_val, val_col, b_desc in reconcile_boxes:
        pt = tf_sim.add_paragraph()
        pt.font.size = Pt(10)
        r1 = pt.add_run()
        r1.text = b_title + ":  "
        r1.font.bold = True
        r1.font.color.rgb = C_GOLD_LIGHT
        r2 = pt.add_run()
        r2.text = b_val + "\n"
        r2.font.bold = True
        r2.font.color.rgb = val_col
        r3 = pt.add_run()
        r3.text = b_desc
        r3.font.color.rgb = C_TEXT_MUTED

    # Right: The 4-Stage Reconciliation Engine
    add_card(s5, Inches(6.8), Inches(1.65), Inches(5.733), Inches(5.2), top_accent=C_SUCCESS)
    tb_eng = s5.shapes.add_textbox(Inches(7.05), Inches(1.8), Inches(5.2), Inches(4.9))
    tf_eng = tb_eng.text_frame
    tf_eng.word_wrap = True

    p = tf_eng.paragraphs[0]
    p.text = "LOGISTRA 4-STAGE RECONCILIATION ENGINE"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = C_GOLD

    stages = [
        ("STAGE 1: Guided Physical Cycle Count",
         "Warehouse staff use barcode/RFID handhelds to count specified bins. Real-time WebSocket sync prevents duplicate count submissions.",
         C_GOLD),
        ("STAGE 2: Instant Variance Detection",
         "The engine computes delta immediately. Classifies variances into overage (phantom stock) vs. shortage (shrinkage/misplacement).",
         C_AMBER),
        ("STAGE 3: Multi-Tier Approval Matrix",
         "Enforces financial governance thresholds:\n• < $100: Auto-adjustment with logging\n• $100 – $1,000: Warehouse Manager authorization\n• > $1,000: Internal Auditor digital sign-off required",
         C_INFO),
        ("STAGE 4: Immutable Ledger Adjustment",
         "Signed adjustments update the inventory database and broadcast events to Accounting and Order Services with user ID and timestamp.",
         C_SUCCESS)
    ]
    for s_title, s_desc, s_col in stages:
        pt = tf_eng.add_paragraph()
        pt.font.size = Pt(10.5)
        r1 = pt.add_run()
        r1.text = "✓ " + s_title + "\n"
        r1.font.bold = True
        r1.font.color.rgb = s_col
        r2 = pt.add_run()
        r2.text = s_desc
        r2.font.color.rgb = C_TEXT_MUTED

    # =========================================================================
    # SLIDE 6: Deep Dive: Inter-Warehouse Custody & In-Transit Void
    # =========================================================================
    s6 = prs.slides.add_slide(blank_layout)
    apply_background(s6)
    add_header(s6, "Deep Dive: Inter-Warehouse Transfers", "Eliminating the 'In-Transit Black Hole'", "Ensuring unbroken chain-of-custody, dual-verification handshakes, and distributed balance consistency", 6)

    # 3 Pipeline Cards with connecting arrows
    steps_pipe = [
        ("PHASE 01: DISPATCH", "Origin Warehouse (e.g. Mumbai)", C_GOLD, [
            "Stock allocated & tagged RESERVED_FOR_TRANSFER.",
            "Locks local orders from claiming outbound stock.",
            "Cryptographic Transfer Manifest QR generated.",
            "Origin ledger decremented only upon security gate checkout."
        ]),
        ("PHASE 02: IN-TRANSIT", "Logistics Carrier Custody", C_AMBER, [
            "Stock transferred to IN_TRANSIT virtual warehouse node.",
            "Total network balance reflects items committed but moving.",
            "Real-time GPS telematics and arrival ETA broadcast.",
            "Carrier assumes formal legal liability tied to manifest hash."
        ]),
        ("PHASE 03: RECEIPT", "Destination Hub (e.g. Delhi NCR)", C_SUCCESS, [
            "Gate arrival scanner matches QR manifest with parcel count.",
            "Automated item-by-item barcode verification check.",
            "Partial receipt immediately raises Discrepancy Ticket.",
            "Verified units increment destination bin ledger; status: COMPLETED."
        ])
    ]
    card_w = Inches(3.64)
    for i, (p_name, p_sub, p_col, bullets) in enumerate(steps_pipe):
        cx = Inches(0.8 + i * 4.04)
        add_card(s6, cx, Inches(1.65), card_w, Inches(5.2), top_accent=p_col)
        tb = s6.shapes.add_textbox(cx + Inches(0.18), Inches(1.8), card_w - Inches(0.36), Inches(4.9))
        tf = tb.text_frame
        tf.word_wrap = True

        p = tf.paragraphs[0]
        p.text = p_name
        p.font.size = Pt(12)
        p.font.bold = True
        p.font.color.rgb = p_col

        ps = tf.add_paragraph()
        ps.text = p_sub
        ps.font.size = Pt(10)
        ps.font.italic = True
        ps.font.color.rgb = C_WHITE

        for b in bullets:
            pb = tf.add_paragraph()
            pb.font.size = Pt(9.5)
            r = pb.add_run()
            r.text = "▸ " + b
            r.font.color.rgb = C_TEXT_LIGHT

    # =========================================================================
    # SLIDE 7: Traditional Monolith vs. LOGISTRA Microservices SOA
    # =========================================================================
    s7 = prs.slides.add_slide(blank_layout)
    apply_background(s7)
    add_header(s7, "Architectural Comparison", "Legacy Monolith vs. LOGISTRA Service-Oriented Architecture", "How decoupled microservices eliminate systemic bottlenecks and single points of failure", 7)

    # High-contrast visual table
    rows = [
        ("Evaluation Dimension", "Legacy Monolithic Inventory", "LOGISTRA Distributed SOA"),
        ("Data Isolation", "Single shared database; table lock contention during peak sales.", "Database-per-service pattern (independent PostgreSQL/H2 schemas)."),
        ("Fault Resilience", "One memory leak or crash crashes entire enterprise warehouse network.", "Fault isolation; Gateway reroutes; microservices operate independently."),
        ("Stock Transfers", "Direct database write; hangs or corrupts state on network timeout.", "Distributed Saga Pattern with compensating rollback transactions."),
        ("Security & Auth", "Server-side stateful sessions; vulnerable to token tampering.", "Stateless JWT with RS256 Asymmetric RSA 2048-bit Cryptography."),
        ("Reconciliation", "Manual batch scripts run overnight; heavy table blocking.", "Continuous event-driven reconciliation with real-time audit ledger."),
        ("Scalability", "Vertical hardware scaling only; expensive server clustering.", "Independent microservice scaling based on regional hub traffic.")
    ]

    t_left = Inches(0.8)
    t_top = Inches(1.65)
    t_width = Inches(11.733)
    t_height = Inches(5.1)
    table_shape = s7.shapes.add_table(len(rows), 3, t_left, t_top, t_width, t_height)
    table = table_shape.table

    table.columns[0].width = Inches(2.3)
    table.columns[1].width = Inches(4.7)
    table.columns[2].width = Inches(4.733)

    for r_idx, row in enumerate(rows):
        for c_idx, val in enumerate(row):
            cell = table.cell(r_idx, c_idx)
            cell.text = val
            p = cell.text_frame.paragraphs[0]
            p.word_wrap = True
            if r_idx == 0:
                cell.fill.solid()
                cell.fill.fore_color.rgb = RGBColor(35, 48, 75)
                p.font.bold = True
                p.font.size = Pt(11)
                p.font.color.rgb = C_GOLD
            else:
                cell.fill.solid()
                cell.fill.fore_color.rgb = C_CARD_BG if r_idx % 2 == 0 else C_CARD_BG_ALT
                p.font.size = Pt(10)
                if c_idx == 0:
                    p.font.bold = True
                    p.font.color.rgb = C_TEXT_LIGHT
                elif c_idx == 1:
                    p.font.color.rgb = C_DANGER
                else:
                    p.font.color.rgb = C_SUCCESS

    # =========================================================================
    # SLIDE 8: LOGISTRA Microservices Technical Architecture
    # =========================================================================
    s8 = prs.slides.add_slide(blank_layout)
    apply_background(s8)
    add_header(s8, "Technical Topology", "LOGISTRA Service Mesh & Microservice Topology", "Modular, decoupled Spring Boot 3 microservices with asymmetric security boundary", 8)

    services = [
        ("API Gateway", "PORT 8080", "Spring Cloud Gateway", C_INFO,
         ["Edge Reverse Proxy", "JWT RS256 Validation", "Direct Port Routing", "Global CORS Filter"]),
        ("Auth Service", "PORT 8081", "Spring Security + JPA", C_GOLD,
         ["User Registration & Login", "7-Tier RBAC Engine", "RSA 2048-bit Key Gen", "Public Key Endpoint"]),
        ("Product Service", "PORT 8082", "Spring Boot + JPA", C_PURPLE,
         ["Master SKU Catalog", "Brand & Category Model", "Barcode & EAN Mapping", "Read-Optimized Cache"]),
        ("Inventory Service", "PORT 8083", "Domain Core Engine", C_SUCCESS,
         ["Multi-Bin Coordinates", "Reconciliation Engine", "Transfer Mesh Dispatch", "Immutable Audit Ledger"]),
        ("Order Service", "PORT 8084", "Saga Orchestrator", C_AMBER,
         ["Procurement & Sales Order", "Distributed Reservation", "Compensating Rollbacks", "Optimal Hub Routing"])
    ]

    card_w = Inches(2.18)
    for i, (name, port, stack, col, bullets) in enumerate(services):
        cx = Inches(0.8 + i * 2.38)
        add_card(s8, cx, Inches(1.65), card_w, Inches(5.2), top_accent=col)
        tb = s8.shapes.add_textbox(cx + Inches(0.12), Inches(1.8), card_w - Inches(0.24), Inches(4.9))
        tf = tb.text_frame
        tf.word_wrap = True
        
        p = tf.paragraphs[0]
        p.text = name
        p.font.size = Pt(11.5)
        p.font.bold = True
        p.font.color.rgb = col

        pp = tf.add_paragraph()
        pp.text = port
        pp.font.size = Pt(10)
        pp.font.bold = True
        pp.font.color.rgb = C_WHITE

        ps = tf.add_paragraph()
        ps.text = stack
        ps.font.size = Pt(9)
        ps.font.italic = True
        ps.font.color.rgb = C_TEXT_MUTED

        for b in bullets:
            pb = tf.add_paragraph()
            pb.font.size = Pt(8.8)
            r = pb.add_run()
            r.text = "▸ " + b
            r.font.color.rgb = C_TEXT_LIGHT

    # =========================================================================
    # SLIDE 9: The 6-Step Operational Lifecycle (Visual Workflow)
    # =========================================================================
    s9 = prs.slides.add_slide(blank_layout)
    apply_background(s9)
    add_header(s9, "Operational Lifecycle", "LOGISTRA End-to-End Workflow: Every Movement Tells a Story", "Seamless operational orchestration from inbound receipt to predictive stock replenishment", 9)

    wf_steps = [
        ("01", "RECEIVE", "Automated Goods Receipt", "Scan vendor shipments on arrival. Automated putaway routing allocates optimum storage bins based on SKU turnover velocity.", C_GOLD),
        ("02", "STORE", "Intelligent Bin Allocation", "Multi-warehouse 3D coordinates (Zone-Aisle-Rack-Shelf). Capacity thresholds prevent warehouse bottleneck congestion.", C_INFO),
        ("03", "TRANSFER", "Custody Handshake", "Digital dispatch with unique transfer manifest QR code. Continuous tracking eliminates unverified in-transit shrinkage.", C_AMBER),
        ("04", "COUNT", "Guided Cycle Counting", "Staff handhelds initiate non-disruptive continuous cycle counts. Eliminates warehouse shutdowns for annual audits.", C_PURPLE),
        ("05", "RECONCILE", "Variance Adjustment", "Automated comparison of system stock vs physical count. Enforces multi-tier manager approval and audit logging.", C_DANGER),
        ("06", "OPTIMIZE", "Predictive Balancing", "Machine learning insights highlight dead stock, fast-moving items, and automated inter-hub balancing recommendations.", C_SUCCESS)
    ]

    for i, (num, title, sub, body, col) in enumerate(wf_steps):
        row = i // 3
        col_idx = i % 3
        cx = Inches(0.8 + col_idx * 4.04)
        cy = Inches(1.65 + row * 2.6)
        add_card(s9, cx, cy, Inches(3.64), Inches(2.4), top_accent=col)
        
        tb = s9.shapes.add_textbox(cx + Inches(0.18), cy + Inches(0.15), Inches(3.28), Inches(2.1))
        tf = tb.text_frame
        tf.word_wrap = True

        p = tf.paragraphs[0]
        p.text = f"STEP {num}: {title}"
        p.font.size = Pt(11.5)
        p.font.bold = True
        p.font.color.rgb = col

        ps = tf.add_paragraph()
        ps.text = sub
        ps.font.size = Pt(10)
        ps.font.bold = True
        ps.font.color.rgb = C_WHITE

        pb = tf.add_paragraph()
        pb.text = body
        pb.font.size = Pt(9)
        pb.font.color.rgb = C_TEXT_MUTED

    # =========================================================================
    # SLIDE 10: Security, Cryptography & Governance Architecture
    # =========================================================================
    s10 = prs.slides.add_slide(blank_layout)
    apply_background(s10)
    add_header(s10, "Security & Governance", "Zero-Trust Security & Role-Based Access Control", "Asymmetric RSA 2048-bit cryptographic verification and strict enterprise authority hierarchy", 10)

    # Left: RS256 Asymmetric Cryptography
    add_card(s10, Inches(0.8), Inches(1.65), Inches(5.6), Inches(5.2), top_accent=C_INFO)
    tb_sec = s10.shapes.add_textbox(Inches(1.05), Inches(1.8), Inches(5.1), Inches(4.9))
    tf_sec = tb_sec.text_frame
    tf_sec.word_wrap = True

    p = tf_sec.paragraphs[0]
    p.text = "ASYMMETRIC RS256 TOKEN CRYPTOGRAPHY"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = C_GOLD

    sec_points = [
        ("The Shared-Secret Flaw (HMAC-SHA256)", "In symmetric signing, every downstream microservice must know the shared secret. If one service is compromised, the entire enterprise token system is cracked."),
        ("The RS256 Asymmetric Solution", "Auth Service creates a private/public RSA 2048-bit keypair on startup. Only Auth Service holds the Private Key required to issue and sign JWT tokens."),
        ("Stateless Wire-Speed Verification", "API Gateway and microservices fetch the Base64 Public Key from /api/auth/public-key. Tokens are validated mathematically without touching the database."),
        ("Zero Network Auth Overhead", "Eliminates database lookup latency on every API request while guaranteeing non-repudiation and cryptographic integrity.")
    ]
    for b_title, b_desc in sec_points:
        pt = tf_sec.add_paragraph()
        pt.font.size = Pt(10)
        r1 = pt.add_run()
        r1.text = "▸ " + b_title + "\n"
        r1.font.bold = True
        r1.font.color.rgb = C_TEXT_LIGHT
        r2 = pt.add_run()
        r2.text = b_desc
        r2.font.color.rgb = C_TEXT_MUTED

    # Right: RBAC Matrix
    add_card(s10, Inches(6.8), Inches(1.65), Inches(5.733), Inches(5.2), top_accent=C_PURPLE)
    tb_rbac = s10.shapes.add_textbox(Inches(7.05), Inches(1.8), Inches(5.2), Inches(4.9))
    tf_rbac = tb_rbac.text_frame
    tf_rbac.word_wrap = True

    p = tf_rbac.paragraphs[0]
    p.text = "ROLE-BASED ACCESS CONTROL (RBAC) MATRIX"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = C_GOLD

    roles_data = [
        ("SUPER_ADMIN", "Full system rights, tenant creation, microservice registry configuration."),
        ("ADMIN", "System configuration, user provisioning, global catalog governance."),
        ("WAREHOUSE_MANAGER", "Approve variance adjustments, authorize outbound inter-hub transfers."),
        ("INVENTORY_MANAGER", "Set SKU reorder thresholds, initiate network-wide cycle counts."),
        ("WAREHOUSE_STAFF", "Barcode scan putaways, perform physical counts, initiate transfer dispatches."),
        ("AUDITOR", "Read-only access to immutable ledger, reconciliation reports, variance history."),
        ("VIEWER", "Executive dashboard visibility, global stock levels, network heatmaps.")
    ]
    for r_name, r_desc in roles_data:
        pt = tf_rbac.add_paragraph()
        pt.font.size = Pt(9.5)
        r1 = pt.add_run()
        r1.text = "• " + r_name + ": "
        r1.font.bold = True
        r1.font.color.rgb = C_GOLD_LIGHT
        r2 = pt.add_run()
        r2.text = r_desc
        r2.font.color.rgb = C_TEXT_MUTED

    # =========================================================================
    # SLIDE 11: Measurable Business ROI & Transformation Metrics
    # =========================================================================
    s11 = prs.slides.add_slide(blank_layout)
    apply_background(s11)
    add_header(s11, "Business Impact", "Measurable ROI: From Operational Bleed to Supply Chain Precision", "Quantitative comparison of enterprise logistics before and after LOGISTRA deployment", 11)

    metrics_comp = [
        ("Stock Accuracy", "88% – 92%", "99.67%", "Eliminates ghost inventory via continuous cycle counts."),
        ("Reconciliation Time", "4 Days (Shutdown)", "Continuous Live", "Replaces annual physical count shutdowns with guided mobile scans."),
        ("Transfer Loss Visibility", "72h Latency", "Instant Real-Time", "Two-phase custody handshake detects transit theft or damage at gate."),
        ("Fulfillment Cycle", "36 – 48 Hours", "6 – 12 Hours", "Dynamic nearest-hub allocation eliminates cross-country misrouting."),
        ("Safety Stock Buffer", "22% Capital Lock-in", "8% Agile Buffer", "Frees millions in working capital by eliminating safety stock padding."),
        ("Audit Compliance", "Paper binder risk", "100% Cryptographic", "Immutable digital logs provide instantaneous SOX/ISO audit readiness.")
    ]

    for i, (m_name, before, after, why) in enumerate(metrics_comp):
        row = i // 3
        col_idx = i % 3
        cx = Inches(0.8 + col_idx * 4.04)
        cy = Inches(1.65 + row * 2.6)
        add_card(s11, cx, cy, Inches(3.64), Inches(2.4), top_accent=C_SUCCESS)

        tb = s11.shapes.add_textbox(cx + Inches(0.18), cy + Inches(0.15), Inches(3.28), Inches(2.1))
        tf = tb.text_frame
        tf.word_wrap = True

        p = tf.paragraphs[0]
        p.text = m_name
        p.font.size = Pt(12)
        p.font.bold = True
        p.font.color.rgb = C_WHITE

        pb = tf.add_paragraph()
        r_b_lbl = pb.add_run()
        r_b_lbl.text = "Legacy: "
        r_b_lbl.font.size = Pt(10.5)
        r_b_lbl.font.bold = True
        r_b_lbl.font.color.rgb = C_DANGER
        r_b_val = pb.add_run()
        r_b_val.text = before + "   →   "
        r_b_val.font.size = Pt(10.5)
        r_b_val.font.color.rgb = C_TEXT_MUTED
        r_a_lbl = pb.add_run()
        r_a_lbl.text = "LOGISTRA: "
        r_a_lbl.font.size = Pt(10.5)
        r_a_lbl.font.bold = True
        r_a_lbl.font.color.rgb = C_SUCCESS
        r_a_val = pb.add_run()
        r_a_val.text = after
        r_a_val.font.size = Pt(10.5)
        r_a_val.font.bold = True
        r_a_val.font.color.rgb = C_SUCCESS

        pw = tf.add_paragraph()
        pw.text = why
        pw.font.size = Pt(9)
        pw.font.color.rgb = C_TEXT_MUTED

    # =========================================================================
    # SLIDE 12: Strategic Recommendations & Next Steps
    # =========================================================================
    s12 = prs.slides.add_slide(blank_layout)
    apply_background(s12)
    add_header(s12, "Strategic Roadmap", "Implementation Blueprint: Phased Enterprise Rollout", "Actionable milestones for transitioning from legacy warehousing to LOGISTRA platform", 12)

    phases = [
        ("PHASE 01: PILOT HUB DEPLOYMENT", "Weeks 1 – 4", C_GOLD, [
            "Deploy Auth, Product, and Inventory services on primary central hub.",
            "Integrate barcode/QR handheld terminals for warehouse floor workers.",
            "Conduct baseline reconciliation to clean initial catalog master data.",
            "Success Gate: >98% scan adherence and zero inventory lock contention."
        ]),
        ("PHASE 02: INTER-HUB TRANSFER MESH", "Weeks 5 – 8", C_AMBER, [
            "Expand LOGISTRA nodes to secondary and regional distribution centers.",
            "Activate Order Service Saga orchestrator for inter-warehouse routing.",
            "Enforce digital gate pass and custody transfer verification at checkpoints.",
            "Success Gate: 100% elimination of unassigned in-transit inventory discrepancies."
        ]),
        ("PHASE 03: ENTERPRISE AUDIT & ERP SYNC", "Weeks 9 – 12", C_SUCCESS, [
            "Connect API Gateway to upstream ERP / eCommerce sales channels.",
            "Automate discrepancy threshold alerts and manager sign-off workflows.",
            "Provide Auditors with cryptographic immutable ledger access.",
            "Success Gate: Full continuous reconciliation without operational shutdowns."
        ])
    ]

    card_w = Inches(3.64)
    for i, (p_title, p_time, col, bullets) in enumerate(phases):
        cx = Inches(0.8 + i * 4.04)
        add_card(s12, cx, Inches(1.65), card_w, Inches(5.2), top_accent=col)
        tb = s12.shapes.add_textbox(cx + Inches(0.18), Inches(1.8), card_w - Inches(0.36), Inches(4.9))
        tf = tb.text_frame
        tf.word_wrap = True

        p = tf.paragraphs[0]
        p.text = p_title
        p.font.size = Pt(11.5)
        p.font.bold = True
        p.font.color.rgb = col

        pt = tf.add_paragraph()
        pt.text = "Timeline: " + p_time
        pt.font.size = Pt(10)
        pt.font.bold = True
        pt.font.color.rgb = C_WHITE

        for b in bullets:
            pb = tf.add_paragraph()
            pb.font.size = Pt(9.5)
            r = pb.add_run()
            r.text = "▸ " + b
            r.font.color.rgb = C_TEXT_LIGHT

    # Save enhanced presentation
    prs.save(output_path)
    print(f"Enhanced presentation successfully saved to: {output_path}")

if __name__ == "__main__":
    out_file = sys.argv[1] if len(sys.argv) > 1 else "LOGISTRA_Problem_Analysis.pptx"
    assets = sys.argv[2] if len(sys.argv) > 2 else "ppt_assets"
    build_enhanced_deck(out_file, assets)
