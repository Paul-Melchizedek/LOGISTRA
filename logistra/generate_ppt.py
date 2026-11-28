import os
import sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

def create_deck(output_path):
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    # Brand Colors
    C_BG_DARK = RGBColor(15, 23, 42)      # #0F172A Slate 900
    C_CARD_DARK = RGBColor(30, 41, 59)    # #1E293B Slate 800
    C_CARD_BORDER = RGBColor(51, 65, 85)  # #334155 Slate 700
    C_GOLD = RGBColor(214, 168, 95)       # #D6A85F Logistra Gold
    C_GOLD_LIGHT = RGBColor(245, 215, 160)
    C_WHITE = RGBColor(255, 255, 255)
    C_TEXT_MUTED = RGBColor(148, 163, 184)# #94A3B8 Slate 400
    C_TEXT_LIGHT = RGBColor(226, 232, 240)# #E2E8F0 Slate 200
    C_DANGER = RGBColor(239, 68, 68)      # Red 500
    C_SUCCESS = RGBColor(34, 197, 94)     # Green 500
    C_INFO = RGBColor(56, 189, 248)       # Sky 400

    blank_layout = prs.slide_layouts[6]

    def add_header(slide, tag, title, subtitle=None):
        # Top banner / tag
        tag_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11.7), Inches(0.4))
        tf_tag = tag_box.text_frame
        tf_tag.word_wrap = True
        p_tag = tf_tag.paragraphs[0]
        p_tag.text = tag.upper()
        p_tag.font.size = Pt(11)
        p_tag.font.bold = True
        p_tag.font.color.rgb = C_GOLD
        
        # Main Title
        title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.7), Inches(11.7), Inches(0.7))
        tf_title = title_box.text_frame
        tf_title.word_wrap = True
        p_title = tf_title.paragraphs[0]
        p_title.text = title
        p_title.font.size = Pt(24)
        p_title.font.bold = True
        p_title.font.color.rgb = C_WHITE

        if subtitle:
            sub_box = slide.shapes.add_textbox(Inches(0.8), Inches(1.35), Inches(11.7), Inches(0.4))
            tf_sub = sub_box.text_frame
            tf_sub.word_wrap = True
            p_sub = tf_sub.paragraphs[0]
            p_sub.text = subtitle
            p_sub.font.size = Pt(13)
            p_sub.font.color.rgb = C_TEXT_MUTED

    def set_slide_background(slide, color=C_BG_DARK):
        background = slide.background
        fill = background.fill
        fill.solid()
        fill.fore_color.rgb = color

    def add_card(slide, left, top, width, height, bg_color=C_CARD_DARK, border_color=C_CARD_BORDER):
        shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        shape.fill.solid()
        shape.fill.fore_color.rgb = bg_color
        shape.line.color.rgb = border_color
        shape.line.width = Pt(1.5)
        return shape

    # =========================================================================
    # SLIDE 1: Title Slide
    # =========================================================================
    s1 = prs.slides.add_slide(blank_layout)
    set_slide_background(s1, C_BG_DARK)

    # Accent decorative border
    dec = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(2.2), Inches(0.12), Inches(3.2))
    dec.fill.solid()
    dec.fill.fore_color.rgb = C_GOLD
    dec.line.fill.background()

    tb = s1.shapes.add_textbox(Inches(1.2), Inches(2.0), Inches(11.0), Inches(3.6))
    tf = tb.text_frame
    tf.word_wrap = True

    p0 = tf.paragraphs[0]
    p0.text = "LOGISTRA ENTERPRISE PLATFORM"
    p0.font.size = Pt(14)
    p0.font.bold = True
    p0.font.color.rgb = C_GOLD

    p1 = tf.add_paragraph()
    p1.text = "Multi-Warehouse Inventory Control &\nPhysical Stock Reconciliation"
    p1.font.size = Pt(36)
    p1.font.bold = True
    p1.font.color.rgb = C_WHITE

    p2 = tf.add_paragraph()
    p2.text = "Comprehensive Problem Analysis, Architectural Root Causes & Solution Blueprint"
    p2.font.size = Pt(16)
    p2.font.color.rgb = C_TEXT_MUTED

    # Footer banner
    foot_card = add_card(s1, Inches(0.8), Inches(6.0), Inches(11.733), Inches(0.85), bg_color=C_CARD_DARK)
    tb_foot = s1.shapes.add_textbox(Inches(1.0), Inches(6.05), Inches(11.3), Inches(0.75))
    tf_foot = tb_foot.text_frame
    p_foot = tf_foot.paragraphs[0]
    p_foot.text = "DOMAIN FOCUS: Supply Chain Visibility | Inter-Warehouse Transfers | Discrepancy Auditing | Event-Driven SOA"
    p_foot.font.size = Pt(11)
    p_foot.font.bold = True
    p_foot.font.color.rgb = C_GOLD_LIGHT

    # =========================================================================
    # SLIDE 2: Executive Summary & The Problem Statement
    # =========================================================================
    s2 = prs.slides.add_slide(blank_layout)
    set_slide_background(s2, C_BG_DARK)
    add_header(s2, "Executive Problem Statement", "The Distributed Inventory Reality: Fragmented, Blind & Inaccurate", "Why multi-facility supply chains bleed capital and lose customer trust")

    # 3 Stat Cards across top
    stats = [
        ("8% – 15%", "Stock Discrepancy Rate", "Average variance between ERP system stock and physical warehouse counts.", C_DANGER),
        ("72+ Hours", "Reconciliation Latency", "Lag between physical discrepancy occurrence and ledger reconciliation.", C_GOLD),
        ("24% Buffer", "Capital Lock-in", "Excess safety stock held across hubs to prevent stockouts caused by bad data.", C_INFO)
    ]
    card_w = Inches(3.64)
    for i, (val, title, desc, color) in enumerate(stats):
        cx = Inches(0.8 + i * 4.04)
        add_card(s2, cx, Inches(1.8), card_w, Inches(1.8))
        tb = s2.shapes.add_textbox(cx + Inches(0.2), Inches(1.9), card_w - Inches(0.4), Inches(1.6))
        tf = tb.text_frame
        tf.word_wrap = True
        p_val = tf.paragraphs[0]
        p_val.text = val
        p_val.font.size = Pt(28)
        p_val.font.bold = True
        p_val.font.color.rgb = color
        
        p_t = tf.add_paragraph()
        p_t.text = title
        p_t.font.size = Pt(13)
        p_t.font.bold = True
        p_t.font.color.rgb = C_WHITE
        
        p_d = tf.add_paragraph()
        p_d.text = desc
        p_d.font.size = Pt(10)
        p_d.font.color.rgb = C_TEXT_MUTED

    # Bottom Core Problem Analysis Card
    add_card(s2, Inches(0.8), Inches(3.85), Inches(11.733), Inches(2.95))
    tb_bot = s2.shapes.add_textbox(Inches(1.1), Inches(4.0), Inches(11.1), Inches(2.65))
    tf_bot = tb_bot.text_frame
    tf_bot.word_wrap = True
    
    p = tf_bot.paragraphs[0]
    p.text = "THE FUNDAMENTAL BREAKDOWN IN MULTI-WAREHOUSE OPERATIONS:"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = C_GOLD

    points = [
        ("Siloed Node Visibility:", "Enterprise warehouses typically operate on fragmented local sheets or batch-synced legacy databases, blinding central management to real-time regional stock levels."),
        ("The 'Ghost Stock' Paradox:", "The management system reports 1,000 units available; the warehouse floor only physically possesses 970 units. The 30 unverified missing units trigger downstream order cancellations."),
        ("The In-Transit Black Hole:", "When Hub A dispatches inventory to Hub B, goods enter an untracked limbo. Neither location owns the stock on their balance sheet, creating discrepancies and theft exposure."),
        ("Manual & Disruptive Audits:", "Reconciling errors requires halting picking operations, paper-based counts, and unverified overrides that destroy compliance and audit trails.")
    ]
    for bold_txt, norm_txt in points:
        pt = tf_bot.add_paragraph()
        pt.font.size = Pt(11)
        run1 = pt.add_run()
        run1.text = "• " + bold_txt + " "
        run1.font.bold = True
        run1.font.color.rgb = C_TEXT_LIGHT
        run2 = pt.add_run()
        run2.text = norm_txt
        run2.font.color.rgb = C_TEXT_MUTED

    # =========================================================================
    # SLIDE 3: The 5 Core Problem Dimensions
    # =========================================================================
    s3 = prs.slides.add_slide(blank_layout)
    set_slide_background(s3, C_BG_DARK)
    add_header(s3, "Domain Analysis", "The 5 Structural Failures of Traditional Inventory Control", "Deconstructing how operations fail across the five key logistics stages")

    dims = [
        ("1. Data Silos & Disconnected Hubs",
         "Independent databases per warehouse lead to zero cross-facility stock visibility.",
         "Central sales accepts orders that a nearby hub could fulfill, but routes to distant hubs due to stale data."),
        
        ("2. Phantom Stock & Physical Shrinkage",
         "Physical reality deviates from the digital ledger due to unrecorded damage, theft, and scanning errors.",
         "ERP reflects inflated available stock, causing sudden fulfillment failure during pick-and-pack."),

        ("3. In-Transit Black Holes",
         "Lack of two-phase digital handshakes during inter-warehouse transfers.",
         "Stock dispatched from Hub A vanishes from ledger before Hub B verifies receipt, losing custody accountability."),

        ("4. Reconciliation Lag & Friction",
         "Physical counting is performed quarterly with paper clipboards instead of continuous cycle audits.",
         "Variance detection takes days; managers approve blind blanket adjustments without root-cause investigation."),

        ("5. Over-Allocation & Race Conditions",
         "Monolithic architectures lock tables during high-volume checkout or double-commit stock.",
         "Same inventory lot is reserved simultaneously across multiple sales channels (B2B, retail, eCommerce).")
    ]

    card_positions = [
        (Inches(0.8), Inches(1.8), Inches(5.7), Inches(2.3)),
        (Inches(6.8), Inches(1.8), Inches(5.7), Inches(2.3)),
        (Inches(0.8), Inches(4.3), Inches(3.7), Inches(2.6)),
        (Inches(4.8), Inches(4.3), Inches(3.7), Inches(2.6)),
        (Inches(8.8), Inches(4.3), Inches(3.7), Inches(2.6)),
    ]

    for (title, desc, impact), (x, y, w, h) in zip(dims, card_positions):
        add_card(s3, x, y, w, h)
        tb = s3.shapes.add_textbox(x + Inches(0.2), y + Inches(0.15), w - Inches(0.4), h - Inches(0.3))
        tf = tb.text_frame
        tf.word_wrap = True
        
        pt = tf.paragraphs[0]
        pt.text = title
        pt.font.size = Pt(13)
        pt.font.bold = True
        pt.font.color.rgb = C_GOLD

        pd = tf.add_paragraph()
        pd.text = desc
        pd.font.size = Pt(11)
        pd.font.color.rgb = C_TEXT_LIGHT

        pi = tf.add_paragraph()
        run1 = pi.add_run()
        run1.text = "Operational Impact: "
        run1.font.bold = True
        run1.font.color.rgb = C_DANGER
        run2 = pi.add_run()
        run2.text = impact
        run2.font.color.rgb = C_TEXT_MUTED
        pi.font.size = Pt(10)

    # =========================================================================
    # SLIDE 4: Root Cause Analysis (Ishikawa / Fishbone Framework)
    # =========================================================================
    s4 = prs.slides.add_slide(blank_layout)
    set_slide_background(s4, C_BG_DARK)
    add_header(s4, "Root Cause Analysis", "Fishbone Decomposition: Why Discrepancies Compound", "Categorization of systemic root causes across People, Process, Technology, and Governance")

    pillars = [
        ("PEOPLE & WORKFORCE", [
            ("Manual Data Entry:", "Workers manually transcribe serial numbers and quantities into spreadsheets."),
            ("Decentralized Culture:", "Individual hub managers prioritize local metrics over network-wide accuracy."),
            ("High Turnover / Training:", "High staff turnover leads to improper barcode scanning and bin placement.")
        ]),
        ("OPERATIONAL PROCESS", [
            ("Periodic vs Continuous:", "Quarterly full-shutdown counts fail to capture daily incremental drift."),
            ("No Custody Handshake:", "Drivers sign physical bills of lading without item-by-item verification."),
            ("Unregulated Write-offs:", "Staff silently discard damaged goods without raising variance tickets.")
        ]),
        ("TECHNOLOGY & ARCHITECTURE", [
            ("Monolithic Database Contention:", "Shared databases lock up under concurrent multi-hub writes."),
            ("Batch Synchronization:", "Legacy systems sync once daily at midnight, causing 24-hr data blind spots."),
            ("No Distributed Transactions:", "Transfers lack Saga pattern; failures leave records half-committed.")
        ]),
        ("GOVERNANCE & AUDIT", [
            ("Lack of Immutable Logs:", "Adjustments overwrite existing records without immutable historical trails."),
            ("Missing RBAC Controls:", "Warehouse staff have permissions to arbitrarily alter system stock numbers."),
            ("Zero Discrepancy Thresholds:", "Small shortages go unnoticed until cumulative variances cause stockouts.")
        ])
    ]

    card_w = Inches(2.78)
    for i, (cat, items) in enumerate(pillars):
        cx = Inches(0.8 + i * 2.98)
        add_card(s4, cx, Inches(1.8), card_w, Inches(5.0))
        tb = s4.shapes.add_textbox(cx + Inches(0.15), Inches(1.95), card_w - Inches(0.3), Inches(4.7))
        tf = tb.text_frame
        tf.word_wrap = True
        
        p_cat = tf.paragraphs[0]
        p_cat.text = cat
        p_cat.font.size = Pt(12)
        p_cat.font.bold = True
        p_cat.font.color.rgb = C_GOLD

        for bold_t, norm_t in items:
            pt = tf.add_paragraph()
            pt.font.size = Pt(10)
            r1 = pt.add_run()
            r1.text = "• " + bold_t + " "
            r1.font.bold = True
            r1.font.color.rgb = C_TEXT_LIGHT
            r2 = pt.add_run()
            r2.text = norm_t
            r2.font.color.rgb = C_TEXT_MUTED

    # =========================================================================
    # SLIDE 5: Deep Dive: The Stock Reconciliation Dilemma
    # =========================================================================
    s5 = prs.slides.add_slide(blank_layout)
    set_slide_background(s5, C_BG_DARK)
    add_header(s5, "Deep Dive: Reconciliation", "System Stock vs. Physical Reality: The Core Discrepancy Cycle", "Detailed breakdown of the physical counting, variance detection, and adjustment workflow")

    # Left Card: The Real-World Discrepancy Example (like the UI widget)
    add_card(s5, Inches(0.8), Inches(1.8), Inches(5.6), Inches(5.0))
    tb_ex = s5.shapes.add_textbox(Inches(1.0), Inches(2.0), Inches(5.2), Inches(4.6))
    tf_ex = tb_ex.text_frame
    tf_ex.word_wrap = True
    
    p = tf_ex.paragraphs[0]
    p.text = "ANATOMY OF A RECONCILIATION EVENT"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = C_GOLD

    steps_desc = [
        ("SKU LGT-1994 (Industrial Sensor Module)", "Central Hub Warehouse - Bin A-14"),
        ("1. System Ledger Record:", "ERP records balance as 1,000 units based on historical POs and invoices."),
        ("2. Physical Cycle Count:", "Barcode scan during guided weekly cycle count totals only 970 physical units."),
        ("3. Automated Variance Flag:", "Intelligent engine flags a SHORTAGE of -30 units (3.0% variance)."),
        ("4. Operational Threshold Breach:", "Variance exceeds 1.5% auto-allowance; locks SKU picking and notifies Warehouse Manager."),
        ("5. Root Cause Investigation:", "18 units found damaged in transit, 12 units misplaced in secondary overflow aisle."),
        ("6. Cryptographic Adjustment:", "Manager signs off on adjustment; immutable audit ledger logs delta with user ID & timestamp.")
    ]
    for b_txt, n_txt in steps_desc:
        pt = tf_ex.add_paragraph()
        pt.font.size = Pt(10.5)
        r1 = pt.add_run()
        r1.text = b_txt + "\n"
        r1.font.bold = True
        r1.font.color.rgb = C_TEXT_LIGHT
        r2 = pt.add_run()
        r2.text = n_txt
        r2.font.color.rgb = C_TEXT_MUTED

    # Right Card: The 4-Stage Reconciliation Architecture
    add_card(s5, Inches(6.8), Inches(1.8), Inches(5.733), Inches(5.0))
    tb_arch = s5.shapes.add_textbox(Inches(7.0), Inches(2.0), Inches(5.333), Inches(4.6))
    tf_arch = tb_arch.text_frame
    tf_arch.word_wrap = True

    p = tf_arch.paragraphs[0]
    p.text = "THE 4-STAGE RECONCILIATION ENGINE"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = C_GOLD

    reconcile_stages = [
        ("Stage 1: Guided Physical Count", "Staff use handheld terminals to scan bins and batch serials; no paper sheets, live WebSocket feedback."),
        ("Stage 2: Instant Variance Detection", "System computes delta immediately; highlights overage (ghost stock) or shortage (shrinkage)."),
        ("Stage 3: Multi-Tier Approval Matrix", "Discrepancies below $100 auto-adjust; $100-$1000 require Warehouse Manager; >$1000 require Auditor sign-off."),
        ("Stage 4: Immutable Ledger & Balance Sync", "Approved adjustments update Inventory database and broadcast events to Accounting and Order services.")
    ]
    for st_title, st_desc in reconcile_stages:
        pt = tf_arch.add_paragraph()
        pt.font.size = Pt(11)
        r1 = pt.add_run()
        r1.text = "• " + st_title + "\n"
        r1.font.bold = True
        r1.font.color.rgb = C_GOLD_LIGHT
        r2 = pt.add_run()
        r2.text = st_desc
        r2.font.color.rgb = C_TEXT_MUTED

    # =========================================================================
    # SLIDE 6: Deep Dive: Inter-Warehouse Transfer & Custody Handshakes
    # =========================================================================
    s6 = prs.slides.add_slide(blank_layout)
    set_slide_background(s6, C_BG_DARK)
    add_header(s6, "Deep Dive: Inter-Warehouse Transfers", "Eliminating the 'In-Transit Black Hole'", "Ensuring continuous custody, dual-verification handshakes, and distributed consistency")

    # 3 Flow Cards
    steps_flow = [
        ("PHASE 1: DISPATCH", "Origin Warehouse (e.g. Mumbai Hub)",
         [
             "Stock allocated and marked as RESERVED_FOR_TRANSFER.",
             "Prevents local sales orders from claiming outbound stock.",
             "Digital Gate Pass and QR Manifest generated with cryptographic hash.",
             "Origin balances decremented only upon gate security checkout."
         ]),
        ("PHASE 2: IN-TRANSIT CUSTODY", "Logistics Carrier / Fleet Tracking",
         [
             "Stock balance moved to IN_TRANSIT virtual warehouse node.",
             "Total network inventory reflects goods are committed but traveling.",
             "Real-time telematics and transfer ETA visible to destination.",
             "Carrier assumes legal custody tied to unique transfer manifest ID."
         ]),
        ("PHASE 3: RECEIPT & VERIFICATION", "Destination Warehouse (e.g. Delhi NCR)",
         [
             "Arrival scanning checks manifest QR code against physical boxes.",
             "System matches received quantity vs dispatched quantity.",
             "Partial receipt triggers automated Discrepancy Ticket on the spot.",
             "Verified units increment destination bin ledger; status: COMPLETED."
         ])
    ]
    card_w = Inches(3.64)
    for i, (ph_name, ph_loc, bullets) in enumerate(steps_flow):
        cx = Inches(0.8 + i * 4.04)
        add_card(s6, cx, Inches(1.8), card_w, Inches(5.0))
        tb = s6.shapes.add_textbox(cx + Inches(0.2), Inches(2.0), card_w - Inches(0.4), Inches(4.6))
        tf = tb.text_frame
        tf.word_wrap = True
        
        p = tf.paragraphs[0]
        p.text = ph_name
        p.font.size = Pt(13)
        p.font.bold = True
        p.font.color.rgb = C_GOLD

        pl = tf.add_paragraph()
        pl.text = ph_loc
        pl.font.size = Pt(11)
        pl.font.italic = True
        pl.font.color.rgb = C_TEXT_LIGHT

        for bullet in bullets:
            pb = tf.add_paragraph()
            pb.font.size = Pt(10)
            r = pb.add_run()
            r.text = "• " + bullet
            r.font.color.rgb = C_TEXT_MUTED

    # =========================================================================
    # SLIDE 7: Traditional Monolith vs. LOGISTRA Microservices SOA
    # =========================================================================
    s7 = prs.slides.add_slide(blank_layout)
    set_slide_background(s7, C_BG_DARK)
    add_header(s7, "Architectural Comparison", "Legacy Monolith vs. LOGISTRA Service-Oriented Architecture", "How modern architectural patterns solve the systemic bottlenecks of legacy ERPs")

    # Table layout
    rows = [
        ("Dimension", "Legacy Monolithic Inventory", "LOGISTRA Distributed SOA"),
        ("Data Isolation", "Single shared DB; row lock contention during peaks.", "Database-per-service pattern (PostgreSQL/H2 per microservice)."),
        ("System Availability", "Single service crash brings down entire warehouse network.", "Fault isolation; Gateway reroutes; services operate autonomously."),
        ("Stock Transfers", "Direct database update; fails mid-way on network timeout.", "Distributed Saga Pattern with compensating transactions."),
        ("Security & Auth", "Session state on server; vulnerable to token tampering.", "Stateless JWT with RS256 Asymmetric RSA Cryptography."),
        ("Reconciliation", "Manual batch scripts run overnight; blocking transactions.", "Continuous event-driven reconciliation with real-time audit trails."),
        ("Scalability", "Vertical scaling only; expensive server clustering.", "Independent microservice scaling based on regional hub load.")
    ]

    t_left = Inches(0.8)
    t_top = Inches(1.8)
    t_width = Inches(11.733)
    t_height = Inches(4.9)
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
                cell.fill.fore_color.rgb = C_CARD_BORDER
                p.font.bold = True
                p.font.size = Pt(12)
                p.font.color.rgb = C_GOLD
            else:
                cell.fill.solid()
                cell.fill.fore_color.rgb = C_CARD_DARK if r_idx % 2 == 0 else C_BG_DARK
                p.font.size = Pt(10.5)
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
    set_slide_background(s8, C_BG_DARK)
    add_header(s8, "Technical Architecture", "LOGISTRA Service Mesh & Microservice Topology", "Modular, decoupled Spring Boot 3 microservices with asymmetric security boundary")

    # 5 Service Cards
    services = [
        ("API Gateway", "Port 8080", "Spring Cloud Gateway",
         ["Global CORS & Reverse Proxy", "JWT Signature Validation (RS256)", "Direct Port Routing & Rate Limiting", "Path Predicates: /api/auth, /api/inventory"]),
        ("Auth Service", "Port 8081", "Spring Security + JPA",
         ["User Registration & Login", "Role-Based Access Control (RBAC)", "RSA 2048-bit Key Pair Generator", "Public Key Distribution Endpoint"]),
        ("Product Service", "Port 8082", "Spring Boot + JPA",
         ["Centralized Master SKU Catalog", "Brand, Category & Dimension Models", "Barcode & EAN-13 Mapping", "Read-Optimized Catalog Caching"]),
        ("Inventory Service", "Port 8083", "Domain Core Engine",
         ["Multi-Warehouse & Bin Allocation", "Physical Stock Reconciliation Engine", "Inter-Warehouse Transfer Orchestration", "Real-Time Stock Movement Audit Log"]),
        ("Order Service", "Port 8084", "Saga Orchestrator",
         ["Procurement & Sales Order Workflows", "Saga Pattern Distributed Reservation", "Stock Release on Payment Failure", "Automated Routing to Optimal Hub"])
    ]

    card_w = Inches(2.18)
    for i, (name, port, stack, bullets) in enumerate(services):
        cx = Inches(0.8 + i * 2.38)
        add_card(s8, cx, Inches(1.8), card_w, Inches(5.0))
        tb = s8.shapes.add_textbox(cx + Inches(0.12), Inches(1.95), card_w - Inches(0.24), Inches(4.7))
        tf = tb.text_frame
        tf.word_wrap = True
        
        p = tf.paragraphs[0]
        p.text = name
        p.font.size = Pt(12)
        p.font.bold = True
        p.font.color.rgb = C_GOLD

        pp = tf.add_paragraph()
        pp.text = port
        pp.font.size = Pt(10)
        pp.font.bold = True
        pp.font.color.rgb = C_INFO

        ps = tf.add_paragraph()
        ps.text = stack
        ps.font.size = Pt(9.5)
        ps.font.italic = True
        ps.font.color.rgb = C_TEXT_MUTED

        for b in bullets:
            pb = tf.add_paragraph()
            pb.font.size = Pt(9)
            r = pb.add_run()
            r.text = "• " + b
            r.font.color.rgb = C_TEXT_LIGHT

    # =========================================================================
    # SLIDE 9: The 6-Step Operational Lifecycle (From Frontend Blueprint)
    # =========================================================================
    s9 = prs.slides.add_slide(blank_layout)
    set_slide_background(s9, C_BG_DARK)
    add_header(s9, "Operational Lifecycle", "LOGISTRA End-to-End Workflow: Every Movement Tells a Story", "Seamless operational orchestration from inbound receipt to predictive stock replenishment")

    wf_steps = [
        ("1. RECEIVE", "Automated Goods Receipt", "Scan vendor shipments on arrival. Automated putaway routing allocates optimum storage bins based on SKU turnover."),
        ("2. STORE", "Intelligent Bin Allocation", "Multi-warehouse 3D coordinates (Zone-Aisle-Rack-Shelf). Capacity management prevents warehouse congestion."),
        ("3. TRANSFER", "Custody Handshake Dispatch", "Digital dispatch with unique transfer manifest QR code. Real-time telemetry prevents goods disappearing in-transit."),
        ("4. COUNT", "Guided Cycle Counting", "Staff handhelds initiate non-disruptive continuous cycle counts. Eliminates warehouse shutdowns for annual audits."),
        ("5. RECONCILE", "Variance Adjustment", "Automated comparison of system stock vs physical count. Enforces manager approval workflows and logs audit records."),
        ("6. OPTIMIZE", "Predictive Balancing", "Machine learning insights highlight dead stock, fast-moving items, and automated inter-hub balancing recommendations.")
    ]

    for i, (title, sub, body) in enumerate(wf_steps):
        row = i // 3
        col = i % 3
        cx = Inches(0.8 + col * 4.04)
        cy = Inches(1.8 + row * 2.5)
        add_card(s9, cx, cy, Inches(3.64), Inches(2.25))
        
        tb = s9.shapes.add_textbox(cx + Inches(0.15), cy + Inches(0.15), Inches(3.34), Inches(1.95))
        tf = tb.text_frame
        tf.word_wrap = True

        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(13)
        p.font.bold = True
        p.font.color.rgb = C_GOLD

        ps = tf.add_paragraph()
        ps.text = sub
        ps.font.size = Pt(11)
        ps.font.bold = True
        ps.font.color.rgb = C_WHITE

        pb = tf.add_paragraph()
        pb.text = body
        pb.font.size = Pt(10)
        pb.font.color.rgb = C_TEXT_MUTED

    # =========================================================================
    # SLIDE 10: Security, Cryptography & Governance Architecture
    # =========================================================================
    s10 = prs.slides.add_slide(blank_layout)
    set_slide_background(s10, C_BG_DARK)
    add_header(s10, "Security & Governance", "Zero-Trust Security & Role-Based Access Control", "Asymmetric RSA 2048-bit cryptographic verification and strict enterprise authority hierarchy")

    # Left: RS256 Cryptography
    add_card(s10, Inches(0.8), Inches(1.8), Inches(5.6), Inches(5.0))
    tb_sec = s10.shapes.add_textbox(Inches(1.0), Inches(2.0), Inches(5.2), Inches(4.6))
    tf_sec = tb_sec.text_frame
    tf_sec.word_wrap = True

    p = tf_sec.paragraphs[0]
    p.text = "ASYMMETRIC RS256 TOKEN CRYPTOGRAPHY"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = C_GOLD

    sec_points = [
        ("Why HMAC-SHA256 Fails at Scale:", "In symmetric signing, every microservice must know the shared secret. If one service is compromised, the entire enterprise token system is compromised."),
        ("The RS256 Asymmetric Solution:", "Auth Service generates a 2048-bit RSA Key Pair. Only Auth Service holds the Private Key to sign tokens."),
        ("Public Key Exposure (/api/auth/public-key):", "API Gateway and microservices fetch or cache the Base64 Public Key to verify tokens statelessly without querying Auth Service on every request."),
        ("Zero Network Auth Overhead:", "API Gateway authenticates requests at wire speed without introducing a database bottleneck or authentication round-trip.")
    ]
    for b_title, b_desc in sec_points:
        pt = tf_sec.add_paragraph()
        pt.font.size = Pt(10.5)
        r1 = pt.add_run()
        r1.text = "• " + b_title + "\n"
        r1.font.bold = True
        r1.font.color.rgb = C_TEXT_LIGHT
        r2 = pt.add_run()
        r2.text = b_desc
        r2.font.color.rgb = C_TEXT_MUTED

    # Right: RBAC Matrix
    add_card(s10, Inches(6.8), Inches(1.8), Inches(5.733), Inches(5.0))
    tb_rbac = s10.shapes.add_textbox(Inches(7.0), Inches(2.0), Inches(5.333), Inches(4.6))
    tf_rbac = tb_rbac.text_frame
    tf_rbac.word_wrap = True

    p = tf_rbac.paragraphs[0]
    p.text = "ROLE-BASED ACCESS CONTROL (RBAC) MATRIX"
    p.font.size = Pt(13)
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
        pt.font.size = Pt(10)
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
    set_slide_background(s11, C_BG_DARK)
    add_header(s11, "Business Impact", "Measurable ROI: From Operational Bleed to Supply Chain Precision", "Quantitative comparison of enterprise logistics before and after LOGISTRA deployment")

    metrics_comp = [
        ("Stock Accuracy", "88% – 92%", "99.67%", "Eliminates ghost inventory via continuous cycle counts."),
        ("Reconciliation Time", "4 Days (Shutdown)", "Instant Continuous", "Replaces annual physical count shutdowns with guided mobile scans."),
        ("Transfer Loss Visibility", "72 Hours Latency", "Immediate Real-Time", "Two-phase custody handshake detects transit theft or damage at gate."),
        ("Order Fulfillment Cycle", "36 – 48 Hours", "6 – 12 Hours", "Dynamic nearest-hub allocation eliminates cross-country misrouting."),
        ("Safety Stock Buffer", "22% Capital Lock-in", "8% Agile Buffer", "Frees millions in working capital by eliminating safety stock padding."),
        ("Audit Compliance", "Paper binder risk", "100% Cryptographic", "Immutable digital logs provide instantaneous SOX/ISO audit readiness.")
    ]

    card_w = Inches(3.64)
    for i, (m_name, before, after, why) in enumerate(metrics_comp):
        row = i // 3
        col = i % 3
        cx = Inches(0.8 + col * 4.04)
        cy = Inches(1.8 + row * 2.5)
        add_card(s11, cx, cy, Inches(3.64), Inches(2.25))

        tb = s11.shapes.add_textbox(cx + Inches(0.15), cy + Inches(0.15), Inches(3.34), Inches(1.95))
        tf = tb.text_frame
        tf.word_wrap = True

        p = tf.paragraphs[0]
        p.text = m_name
        p.font.size = Pt(13)
        p.font.bold = True
        p.font.color.rgb = C_WHITE

        pb = tf.add_paragraph()
        r_b_lbl = pb.add_run()
        r_b_lbl.text = "Legacy: "
        r_b_lbl.font.size = Pt(11)
        r_b_lbl.font.bold = True
        r_b_lbl.font.color.rgb = C_DANGER
        r_b_val = pb.add_run()
        r_b_val.text = before + "   →   "
        r_b_val.font.size = Pt(11)
        r_b_val.font.color.rgb = C_TEXT_MUTED
        r_a_lbl = pb.add_run()
        r_a_lbl.text = "LOGISTRA: "
        r_a_lbl.font.size = Pt(11)
        r_a_lbl.font.bold = True
        r_a_lbl.font.color.rgb = C_SUCCESS
        r_a_val = pb.add_run()
        r_a_val.text = after
        r_a_val.font.size = Pt(11)
        r_a_val.font.bold = True
        r_a_val.font.color.rgb = C_SUCCESS

        pw = tf.add_paragraph()
        pw.text = why
        pw.font.size = Pt(9.5)
        pw.font.color.rgb = C_TEXT_MUTED

    # =========================================================================
    # SLIDE 12: Strategic Recommendations & Next Steps
    # =========================================================================
    s12 = prs.slides.add_slide(blank_layout)
    set_slide_background(s12, C_BG_DARK)
    add_header(s12, "Strategic Roadmap", "Implementation Blueprint: Phased Enterprise Rollout", "Actionable milestones for transitioning from legacy warehousing to LOGISTRA platform")

    phases = [
        ("PHASE 1: PILOT HUB DEPLOYMENT", "Weeks 1 – 4",
         [
             "Deploy Auth, Product, and Inventory services on primary central hub.",
             "Integrate barcode/QR handheld terminals for warehouse floor workers.",
             "Conduct baseline reconciliation to clean initial catalog master data.",
             "Success Gate: >98% scan adherence and zero inventory lock contention."
         ]),
        ("PHASE 2: INTER-HUB TRANSFER MESH", "Weeks 5 – 8",
         [
             "Expand LOGISTRA nodes to secondary and regional distribution centers.",
             "Activate Order Service Saga orchestrator for inter-warehouse routing.",
             "Enforce digital gate pass and custody transfer verification at checkpoints.",
             "Success Gate: 100% elimination of unassigned in-transit inventory discrepancies."
         ]),
        ("PHASE 3: ENTERPRISE AUDIT & ERP INTEGRATION", "Weeks 9 – 12",
         [
             "Connect API Gateway to upstream ERP / eCommerce sales channels.",
             "Automate discrepancy threshold alerts and manager sign-off workflows.",
             "Provide Auditors with cryptographic immutable ledger access.",
             "Success Gate: Full continuous reconciliation without operational shutdowns."
         ])
    ]

    card_w = Inches(3.64)
    for i, (p_title, p_time, bullets) in enumerate(phases):
        cx = Inches(0.8 + i * 4.04)
        add_card(s12, cx, Inches(1.8), card_w, Inches(5.0))
        tb = s12.shapes.add_textbox(cx + Inches(0.18), Inches(2.0), card_w - Inches(0.36), Inches(4.6))
        tf = tb.text_frame
        tf.word_wrap = True

        p = tf.paragraphs[0]
        p.text = p_title
        p.font.size = Pt(12)
        p.font.bold = True
        p.font.color.rgb = C_GOLD

        pt = tf.add_paragraph()
        pt.text = p_time
        pt.font.size = Pt(11)
        pt.font.bold = True
        pt.font.color.rgb = C_INFO

        for b in bullets:
            pb = tf.add_paragraph()
            pb.font.size = Pt(10)
            r = pb.add_run()
            r.text = "• " + b
            r.font.color.rgb = C_TEXT_LIGHT

    # Save presentation
    prs.save(output_path)
    print(f"Presentation saved successfully to: {output_path}")

if __name__ == "__main__":
    out_file = sys.argv[1] if len(sys.argv) > 1 else "LOGISTRA_Problem_Analysis.pptx"
    create_deck(out_file)
