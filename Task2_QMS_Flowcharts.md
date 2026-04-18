# QMS Module Flowcharts

These flowcharts are provided as text-based diagrams that you can use as templates to create hand-drawn or digital visuals for your video presentation.

---

## 1. Deviation Management Flow

```
┌─────────────────────────────────────────────────────────────────┐
│                    DEVIATION MANAGEMENT FLOW                    │
└─────────────────────────────────────────────────────────────────┘

┌──────────────┐
│ DEVIATION    │
│ IDENTIFIED   │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ DEVIATION    │
│ REPORTED     │
│ (QMS System) │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ INITIAL      │
│ ASSESSMENT   │
│ (QA Officer) │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ CLASSIFY:    │
│ Critical /   │
│ Major /      │
│ Minor        │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ INVESTIGATION│
│ (Root Cause) │
│ 5 Whys /     │
│ Fishbone     │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ ROOT CAUSE   │
│ IDENTIFIED   │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ IMPACT       │
│ ASSESSMENT   │
│ (Product /   │
│ Patient /    │
│ Regulatory) │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ CORRECTIVE   │
│ ACTIONS      │
│ (Immediate)  │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ PREVENTIVE   │
│ ACTIONS      │
│ (Long-term)  │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ APPROVAL &   │
│ CLOSURE      │
│ (QA Manager) │
└──────────────┘
```

---

## 2. CAPA Flow

```
┌─────────────────────────────────────────────────────────────────┐
│                        CAPA FLOW                                │
└─────────────────────────────────────────────────────────────────┘

┌──────────────┐
│ CAPA         │
│ INITIATED    │
│ (Trigger:    │
│ Deviation /  │
│ Complaint /  │
│ Audit)       │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ CAPA         │
│ ASSESSMENT   │
│ (Level 1/2/3)│
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ ROOT CAUSE   │
│ ANALYSIS     │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ CAPA PLAN    │
│ DEVELOPED    │
│ (Corrective  │
│ & Preventive)│
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ IMPLEMENTA-  │
│ TION         │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ VERIFICATION │
│ (Effectiven- │
│ ess Check)   │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ CLOSURE      │
│ (QA Manager) │
└──────────────┘
```

---

## 3. Product Complaints Flow

```
┌─────────────────────────────────────────────────────────────────┐
│                   PRODUCT COMPLAINTS FLOW                       │
└─────────────────────────────────────────────────────────────────┘

┌──────────────┐
│ COMPLAINT    │
│ RECEIVED     │
│ (HCP /       │
│ Patient /    │
│ Distributor) │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ TRIAGE       │
│ Classify:    │
│ Quality /    │
│ Safety /     │
│ Efficacy     │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ ASSESSMENT   │
│ Severity &   │
│ Impact       │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ INVESTIGATION│
│ (Batch       │
│ Records /    │
│ Testing)     │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ ROOT CAUSE   │
│ DETERMINED   │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ RESPONSE &   │
│ RESOLUTION   │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ REGULATORY    │
│ REPORTING    │
│ (If required)│
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ TREND        │
│ ANALYSIS     │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ CLOSURE      │
└──────────────┘
```

---

## 4. Recall Management Flow

```
┌─────────────────────────────────────────────────────────────────┐
│                    RECALL MANAGEMENT FLOW                      │
└─────────────────────────────────────────────────────────────────┘

┌──────────────┐
│ RECALL       │
│ DECISION     │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ CLASSIFY:    │
│ Class I /    │
│ Class II /   │
│ Class III    │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ RECALL PLAN  │
│ DEVELOPED    │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ REGULATORY   │
│ NOTIFICATION │
│ (FDA within  │
│ 24h for I)   │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ CUSTOMER     │
│ NOTIFICATION │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ PRODUCT      │
│ RETRIEVAL    │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ EFFECTIVENESS│
│ CHECK        │
│ (95% for I)  │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ DISPOSITION  │
│ (Destroy /   │
│ Rework)      │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ FINAL REPORT │
│ TO FDA       │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ CLOSURE      │
└──────────────┘
```

---

## 5. Adverse Event Reporting Flow

```
┌─────────────────────────────────────────────────────────────────┐
│                ADVERSE EVENT REPORTING FLOW                    │
└─────────────────────────────────────────────────────────────────┘

┌──────────────┐
│ EVENT        │
│ DETECTED     │
│ (Complaint / │
│ Literature / │
│ Study)       │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ INITIAL      │
│ ASSESSMENT   │
│ (Medical     │
│ Review)      │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ CASE ENTRY   │
│ (Pharmaco-   │
│ vigilance)   │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ CAUSALITY    │
│ ASSESSMENT   │
│ (WHO-UMC /   │
│ Naranjo)     │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ REGULATORY   │
│ DETERMINATION│
│ (Reportable?)│
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ ICSR         │
│ PREPARATION  │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ REGULATORY   │
│ SUBMISSION   │
│ (FDA / EMA)  │
│ (15 days)    │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ SIGNAL       │
│ DETECTION    │
│ (Trend       │
│ Analysis)    │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ LABEL UPDATES│
│ (If needed)  │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ CLOSURE      │
└──────────────┘
```

---

## 6. Supplier Management Flow

```
┌─────────────────────────────────────────────────────────────────┐
│                   SUPPLIER MANAGEMENT FLOW                      │
└─────────────────────────────────────────────────────────────────┘

┌──────────────┐
│ SUPPLIER     │
│ IDENTIFIED   │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ QUALIFICATION│
│ QUESTIONNAIRE│
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ SUPPLIER     │
│ AUDIT        │
│ (On-site)    │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ QUALIFICATION│
│ DECISION     │
│ (Qualified / │
│ Conditional) │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ QUALITY      │
│ AGREEMENT    │
│ SIGNED       │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ INCOMING     │
│ MATERIAL     │
│ TESTING      │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ ONGOING      │
│ MONITORING   │
│ (Performance │
│ Metrics)     │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ PERIODIC     │
│ RE-AUDIT     │
│ (2-3 years)  │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ CHANGE       │
│ MANAGEMENT   │
│ (Supplier    │
│ Changes)     │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ ISSUE        │
│ MANAGEMENT   │
│ (CAPA /      │
│ Probation)   │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ SUPPLIER     │
│ TERMINATION  │
│ (If needed)  │
└──────────────┘
```

---

## 7. QMS Module Integration Flow

```
┌─────────────────────────────────────────────────────────────────┐
│                 QMS MODULE INTEGRATION                          │
└─────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│                    IN-PROCESS QUALITY                        │
│  ┌──────────────┐    ┌──────────────┐                      │
│  │ Deviation    │───▶│    CAPA      │                      │
│  │ Management   │    │              │                      │
│  └──────────────┘    └──────────────┘                      │
└─────────────────────────────────────────────────────────────┘
                          │
                          ▼
┌─────────────────────────────────────────────────────────────┐
│                   IN-PRODUCT QUALITY                         │
│  ┌──────────────┐    ┌──────────────┐    ┌──────────────┐│
│  │ Product      │───▶│    Recall    │───▶│ Adverse      ││
│  │ Complaints   │    │ Management   │    │ Event        ││
│  └──────────────┘    └──────────────┘    │ Reporting     ││
│                                         └──────────────┘│
└─────────────────────────────────────────────────────────────┘
                          │
                          ▼
┌─────────────────────────────────────────────────────────────┐
│                    QMS MANAGEMENT                            │
│  ┌──────────────┐                                            │
│  │ Supplier     │                                            │
│  │ Management   │                                            │
│  └──────────────┘                                            │
└─────────────────────────────────────────────────────────────┘
```

---

## Instructions for Creating Visuals

For your video presentation, you should create hand-drawn or digital versions of these flowcharts. Here are some suggestions:

### Hand-Drawn Approach
- Use white paper or a whiteboard
- Draw boxes for each step
- Use arrows to show flow direction
- Use different colors for different modules
- Add labels and brief descriptions

### Digital Approach
- Use PowerPoint, Keynote, or similar software
- Create simple shapes (rectangles, diamonds for decisions)
- Use arrows to connect steps
- Add text labels
- Use consistent color scheme

### Tips for Video Recording
1. Show one flowchart at a time
2. Walk through each step in the flow
3. Explain the purpose of each module
4. Use the API and Raw Material examples from the documentation
5. Explain the roles from SME perspectives
6. Keep visuals clear and readable on camera

Remember: The assignment specifically requires hand-drawn or digital visuals, NOT AI-generated ones.
