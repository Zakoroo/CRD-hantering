// src/data/dummyData.js

// TAGS – globala taggar med färg
export const dummyTags = [
  { id: 1, label: "Payments", color: "blue" },
  { id: 2, label: "Security", color: "red" },
  { id: 3, label: "Performance", color: "green" },
  { id: 4, label: "Compliance", color: "purple" },

  { id: 5, label: "UX", color: "#f97316" },
  { id: 6, label: "Accessibility", color: "#0d9488" },
  { id: 7, label: "Mobile", color: "#22c55e" },
  { id: 8, label: "Web", color: "#3b82f6" },
  { id: 9, label: "Backend", color: "#4b5563" },
  { id: 10, label: "Reporting", color: "#7c3aed" },
  { id: 11, label: "Logging", color: "#6b7280" },
  { id: 12, label: "Analytics", color: "#38bdf8" },
  { id: 13, label: "Notifications", color: "#facc15" },
  { id: 14, label: "Onboarding", color: "#ec4899" },
  { id: 15, label: "Admin", color: "#8b5cf6" },

  // extra taggar som används i requirements nedan
  { id: 16, label: "KYC", color: "#14b8a6" },
  { id: 17, label: "API", color: "#60a5fa" },
  { id: 18, label: "Fraud", color: "#ef4444" },
  { id: 19, label: "Infrastructure", color: "#64748b" },
  { id: 20, label: "Observability", color: "#94a3b8" },
  { id: 21, label: "RBAC", color: "#a78bfa" },
  { id: 22, label: "Data", color: "#22c55e" },
  { id: 23, label: "Search", color: "#f59e0b" },
  { id: 24, label: "Documents", color: "#0ea5e9" },
  { id: 25, label: "Risk", color: "#fb7185" },
  { id: 26, label: "Core", color: "#334155" },
];

// PRODUCTS – en massa produkter så Products-panelen blir rolig
export const dummyProducts = [
  { id: 1, name: "Mobile Banking App (iOS)", count: 24 },
  { id: 2, name: "Mobile Banking App (Android)", count: 21 },
  { id: 3, name: "Web Banking Portal", count: 37 },
  { id: 4, name: "Internal Admin Portal", count: 18 },
  { id: 5, name: "Loan Application Flow", count: 29 },
  { id: 6, name: "Mortgage Calculator", count: 11 },
  { id: 7, name: "Card Management Service", count: 17 },
  { id: 8, name: "KYC Verification Service", count: 9 },
  { id: 9, name: "Fraud Detection Engine", count: 14 },
  { id: 10, name: "Notification Service", count: 16 },
  { id: 11, name: "Reporting Dashboard", count: 22 },
  { id: 12, name: "Customer Support Chat", count: 8 },
  { id: 13, name: "API Gateway", count: 19 },
  { id: 14, name: "Authentication Service", count: 25 },
  { id: 15, name: "Logging & Monitoring", count: 33 },
  { id: 16, name: "Analytics Platform", count: 27 },
  { id: 17, name: "Document Upload Service", count: 13 },
  { id: 18, name: "Onboarding Wizard", count: 20 },
  { id: 19, name: "Payments Processor", count: 31 },
  { id: 20, name: "Savings Goals Module", count: 12 },
  { id: 21, name: "Standing Order Manager", count: 7 },
  { id: 22, name: "FX Conversion Service", count: 6 },
  { id: 23, name: "Investment Overview", count: 15 },
  { id: 24, name: "Open Banking API", count: 10 },
  { id: 25, name: "Credit Scoring Engine", count: 9 },

  // extra produkter för mer variation
  { id: 26, name: "Core Banking Adapter", count: 12 },
  { id: 27, name: "Customer Data Platform", count: 9 },
  { id: 28, name: "Search Service", count: 7 },
  { id: 29, name: "Data Warehouse ETL", count: 10 },
  { id: 30, name: "Service Mesh", count: 6 },
  { id: 31, name: "Feature Flag Service", count: 8 },
  { id: 32, name: "Audit Trail Service", count: 9 },
  { id: 33, name: "Consent Manager", count: 5 },
  { id: 34, name: "Risk Rules Engine", count: 6 },
  { id: 35, name: "Rate Limiting Service", count: 4 },
];

// REQUIREMENTS – MUST/SHOULD/COULD grupper + ARCHITECTURE
export const dummyRequirements = [
  // ----------------------------------------------------
  // ARCHITECTURE REQUIREMENTS (många fler)
  // ----------------------------------------------------
  {
    id: 101,
    groupId: 1001,
    importance: "ARCHITECTURE",
    title: "Authentication architecture",
    description:
      "Centralised authentication using BankID and OAuth2/OIDC for all channels.",
    tags: "Security, Backend, API",
    attachments: "auth-context-diagram.png",
    productIds: [1, 2, 3, 14, 13],
  },
  {
    id: 102,
    groupId: 1002,
    importance: "ARCHITECTURE",
    title: "Account overview aggregation",
    description:
      "Single aggregation service for balances and recent transactions.",
    tags: "Backend, Performance, API",
    attachments: null,
    productIds: [1, 2, 3, 26],
  },
  {
    id: 103,
    groupId: 1003,
    importance: "ARCHITECTURE",
    title: "Payments processing architecture",
    description:
      "Dedicated payments domain with idempotent APIs and compensating actions.",
    tags: "Payments, Backend, Compliance, API",
    attachments: null,
    productIds: [1, 2, 3, 19, 13],
  },
  {
    id: 104,
    groupId: 1004,
    importance: "ARCHITECTURE",
    title: "Notifications architecture",
    description:
      "Central event bus fan-out to push, email and in-app notifications.",
    tags: "Notifications, Backend, Performance",
    attachments: null,
    productIds: [1, 2, 3, 10, 16],
  },
  {
    id: 105,
    groupId: 1005,
    importance: "ARCHITECTURE",
    title: "Transactions querying architecture",
    description:
      "Read-optimised store for recent transactions with filtering and search.",
    tags: "Backend, Performance, Analytics, Search",
    attachments: null,
    productIds: [1, 2, 3, 28, 16],
  },
  {
    id: 106,
    groupId: 1006,
    importance: "ARCHITECTURE",
    title: "Admin portal architecture",
    description:
      "Isolated admin frontend talking to internal admin APIs with strict RBAC.",
    tags: "Admin, Security, Backend, RBAC",
    attachments: null,
    productIds: [4],
  },
  {
    id: 107,
    groupId: 1007,
    importance: "ARCHITECTURE",
    title: "Onboarding & KYC architecture",
    description:
      "Separated onboarding flow service integrated with external KYC provider.",
    tags: "Onboarding, KYC, Compliance, Backend",
    attachments: null,
    productIds: [1, 2, 3, 8, 18],
  },
  {
    id: 108,
    groupId: 1008,
    importance: "ARCHITECTURE",
    title: "Reporting & data warehouse",
    description:
      "ETL pipeline from core systems into a central data warehouse for reporting.",
    tags: "Reporting, Analytics, Backend, Data",
    attachments: null,
    productIds: [11, 29],
  },
  {
    id: 109,
    groupId: 1009,
    importance: "ARCHITECTURE",
    title: "Logging & monitoring platform",
    description:
      "Central logging, metrics and alerting platform integrated with all services.",
    tags: "Logging, Observability, Backend, Infrastructure",
    attachments: null,
    productIds: [15, 30],
  },
  {
    id: 110,
    groupId: 1010,
    importance: "ARCHITECTURE",
    title: "Scalable API platform",
    description:
      "API gateway with rate limiting, caching and autoscaling of backend services.",
    tags: "Performance, Backend, API, Infrastructure",
    attachments: null,
    productIds: [13, 35],
  },
  {
    id: 111,
    groupId: 1011,
    importance: "ARCHITECTURE",
    title: "Accessibility baseline architecture",
    description:
      "Shared UI components designed to meet accessibility requirements.",
    tags: "Accessibility, UX, Web",
    attachments: null,
    productIds: [3, 4],
  },
  {
    id: 112,
    groupId: 1012,
    importance: "ARCHITECTURE",
    title: "Fraud detection & signals",
    description:
      "Event-driven fraud signals pipeline with scoring and step-up verification.",
    tags: "Fraud, Security, Analytics, Backend",
    attachments: null,
    productIds: [9, 19, 13, 34],
  },
  {
    id: 113,
    groupId: 1013,
    importance: "ARCHITECTURE",
    title: "Documents & uploads",
    description:
      "Secure document upload and storage with virus scanning and audit trail.",
    tags: "Documents, Security, Compliance, Backend",
    attachments: null,
    productIds: [17, 32],
  },
  {
    id: 114,
    groupId: 1014,
    importance: "ARCHITECTURE",
    title: "Consent & Open Banking",
    description:
      "Central consent manager for PSD2/Open Banking scopes and revocation.",
    tags: "Compliance, Security, API, Data",
    attachments: null,
    productIds: [24, 33],
  },
  {
    id: 115,
    groupId: 1015,
    importance: "ARCHITECTURE",
    title: "Feature flags & rollout",
    description:
      "Controlled rollouts with feature flags, staged ramp and kill-switches.",
    tags: "Infrastructure, Backend, Performance",
    attachments: null,
    productIds: [31, 1, 2, 3],
  },
  {
    id: 116,
    groupId: 1016,
    importance: "ARCHITECTURE",
    title: "Customer data platform baseline",
    description:
      "Unified customer profile with event ingestion and privacy controls.",
    tags: "Data, Analytics, Compliance, Backend",
    attachments: null,
    productIds: [27, 16, 29],
  },
  {
    id: 117,
    groupId: 1017,
    importance: "ARCHITECTURE",
    title: "Audit trail & immutability",
    description:
      "Append-only audit trail for sensitive operations with retention policies.",
    tags: "Compliance, Security, Logging, Backend",
    attachments: null,
    productIds: [32, 15],
  },
  {
    id: 118,
    groupId: 1018,
    importance: "ARCHITECTURE",
    title: "Risk rules engine integration",
    description:
      "Configurable risk rules engine integrated into onboarding and payments.",
    tags: "Risk, Compliance, Backend, Analytics",
    attachments: null,
    productIds: [34, 25, 19, 8],
  },
  {
    id: 119,
    groupId: 1019,
    importance: "ARCHITECTURE",
    title: "Search architecture",
    description:
      "Central search service with indexing, relevance tuning and access control.",
    tags: "Search, Backend, Performance, Security",
    attachments: null,
    productIds: [28, 4, 3],
  },
  {
    id: 120,
    groupId: 1020,
    importance: "ARCHITECTURE",
    title: "Core banking integration layer",
    description:
      "Adapters and contracts for core banking, with retries and circuit breakers.",
    tags: "Core, Backend, Performance, Infrastructure",
    attachments: null,
    productIds: [26, 13],
  },

  // ----------------------------------------------------
  // GROUPS (massor av MUST utan SHOULD/COULD etc)
  // ----------------------------------------------------

  // GROUP 1 – Login & auth (MUST+SHOULD+COULD)
  {
    id: 1,
    groupId: 1,
    importance: "MUST",
    title: "User can log in with BankID in mobile apps",
    description:
      "Allow customers to log in using BankID in both iOS and Android apps.",
    tags: "Security, Mobile, UX",
    attachments: "login-flow-mobile.png, auth-sequence-mobile.pdf",
    architectureIds: [101],
    productIds: [1, 2, 3, 14, 13],
  },
  {
    id: 2,
    groupId: 1,
    importance: "SHOULD",
    title: "Remember trusted device",
    description: "Remember trusted devices for 30 days to reduce login friction.",
    tags: "Security, UX, Mobile",
    attachments: null,
    architectureIds: [101],
    productIds: [1, 2, 3, 14, 13],
  },
  {
    id: 3,
    groupId: 1,
    importance: "COULD",
    title: "Biometric fallback when BankID is unavailable",
    description:
      "Offer FaceID/TouchID/Android biometrics when BankID is temporarily unavailable.",
    tags: "Security, UX, Mobile",
    attachments: null,
    architectureIds: [101],
    productIds: [1, 2, 3, 14, 13],
  },

  // GROUP 2 – Account overview (MUST+SHOULD men ingen COULD)
  {
    id: 4,
    groupId: 2,
    importance: "MUST",
    title: "Account overview loads under 2 seconds",
    description:
      "Display all accounts and balances within 2 seconds for 95% of requests.",
    tags: "Performance, UX, Web, Mobile",
    attachments: "account-overview-wireframe.png",
    architectureIds: [102],
    productIds: [1, 2, 3, 26],
  },
  {
    id: 5,
    groupId: 2,
    importance: "SHOULD",
    title: "Display last 10 transactions per account",
    description:
      "Show the 10 most recent transactions directly in the overview screen.",
    tags: "UX, Web, Mobile",
    attachments: null,
    architectureIds: [102, 105],
    productIds: [1, 2, 3, 26],
  },

  // GROUP 3 – Payments (bara MUST)
  {
    id: 6,
    groupId: 3,
    importance: "MUST",
    title: "Single domestic payment",
    description:
      "Support single domestic payments with OCR and message to recipient.",
    tags: "Payments, Compliance, UX",
    attachments: null,
    architectureIds: [103],
    productIds: [1, 2, 3, 19, 13],
  },

  // GROUP 4 – Scheduled payments (MUST+COULD, ingen SHOULD)
  {
    id: 7,
    groupId: 4,
    importance: "MUST",
    title: "Scheduled domestic payments",
    description: "Allow users to schedule future-dated domestic payments.",
    tags: "Payments, UX, Web, Mobile",
    attachments: null,
    architectureIds: [103],
    productIds: [1, 2, 3, 19, 13],
  },
  {
    id: 8,
    groupId: 4,
    importance: "COULD",
    title: "Payment templates for frequent payees",
    description:
      "Let users save and reuse templates for frequently used recipients.",
    tags: "Payments, UX, Mobile",
    attachments: null,
    architectureIds: [103],
    productIds: [1, 2, 3, 19, 13],
  },

  // GROUP 5 – Notifications (MUST+SHOULD+COULD)
  {
    id: 9,
    groupId: 5,
    importance: "MUST",
    title: "Push notification on incoming salary",
    description:
      "Send push notification when salary is detected on a salary-marked account.",
    tags: "Notifications, Analytics, Mobile",
    attachments: null,
    architectureIds: [104],
    productIds: [1, 2, 3, 10, 16],
  },
  {
    id: 10,
    groupId: 5,
    importance: "SHOULD",
    title: "Email notification for large outgoing payments",
    description:
      "Notify customers by email when outgoing payments exceed configured threshold.",
    tags: "Notifications, Security, Web",
    attachments: null,
    architectureIds: [104],
    productIds: [1, 2, 3, 10, 16],
  },
  {
    id: 11,
    groupId: 5,
    importance: "COULD",
    title: "In-app notification center",
    description: "Aggregate all notifications in an in-app notification center.",
    tags: "Notifications, UX, Mobile, Web",
    attachments: null,
    architectureIds: [104],
    productIds: [1, 2, 3, 10, 16],
  },

  // GROUP 6 – Admin search (bara MUST)
  {
    id: 12,
    groupId: 6,
    importance: "MUST",
    title: "Admin can search customers by SSN",
    description:
      "Allow internal staff to search and open customer overview by SSN.",
    tags: "Admin, Backend, Security, RBAC",
    attachments: null,
    architectureIds: [106, 119],
    productIds: [4],
  },

  // GROUP 7 – Admin impersonation (MUST+SHOULD, ingen COULD)
  {
    id: 13,
    groupId: 7,
    importance: "MUST",
    title: "Admin can view customer profile with access control",
    description:
      "Admins can access customer profile screens only with proper roles.",
    tags: "Admin, Security, RBAC",
    attachments: null,
    architectureIds: [106],
    productIds: [4],
  },
  {
    id: 14,
    groupId: 7,
    importance: "SHOULD",
    title: "Admin can impersonate customer in read-only mode",
    description:
      "Admins can open customer’s view in read-only mode for troubleshooting.",
    tags: "Admin, Compliance, UX, RBAC",
    attachments: null,
    architectureIds: [106],
    productIds: [4],
  },

  // GROUP 8 – Onboarding (MUST+SHOULD+COULD)
  {
    id: 15,
    groupId: 8,
    importance: "MUST",
    title: "Digital onboarding with KYC",
    description:
      "New customers can onboard digitally using KYC service and BankID.",
    tags: "Onboarding, KYC, Compliance, Mobile, Web",
    attachments: "kyc-flow.png",
    architectureIds: [107, 101],
    productIds: [1, 2, 3, 8, 18],
  },
  {
    id: 16,
    groupId: 8,
    importance: "SHOULD",
    title: "Pre-filled forms based on BankID data",
    description:
      "Use BankID and KYC data to prefill onboarding forms where allowed.",
    tags: "Onboarding, UX, Compliance",
    attachments: null,
    architectureIds: [107, 101],
    productIds: [1, 2, 3, 8, 18],
  },
  {
    id: 17,
    groupId: 8,
    importance: "COULD",
    title: "Real-time risk scoring during onboarding",
    description:
      "Perform real-time risk scoring to adapt onboarding questions.",
    tags: "Onboarding, Analytics, Risk, Compliance",
    attachments: null,
    architectureIds: [107, 118],
    productIds: [1, 2, 3, 8, 18],
  },

  // GROUP 9 – Fraud (bara MUST)
  {
    id: 18,
    groupId: 9,
    importance: "MUST",
    title: "Fraud scoring for high-risk payments",
    description:
      "Apply fraud scoring to payments above threshold and require step-up verification.",
    tags: "Fraud, Security, Payments, Risk",
    attachments: null,
    architectureIds: [112, 103, 118],
    productIds: [9, 19, 13, 34],
  },

  // GROUP 10 – Documents (MUST+COULD, ingen SHOULD)
  {
    id: 19,
    groupId: 10,
    importance: "MUST",
    title: "Customers can upload documents in onboarding",
    description:
      "Document upload with status tracking and secure storage.",
    tags: "Documents, Onboarding, Security",
    attachments: null,
    architectureIds: [113, 107],
    productIds: [17, 32],
  },
  {
    id: 20,
    groupId: 10,
    importance: "COULD",
    title: "Automatic document classification",
    description:
      "Auto-classify uploaded documents and suggest missing documents.",
    tags: "Documents, Analytics, UX",
    attachments: null,
    architectureIds: [113, 116],
    productIds: [17, 32],
  },

  // GROUP 11 – Logging (MUST+SHOULD, ingen COULD)
  {
    id: 21,
    groupId: 11,
    importance: "MUST",
    title: "Structured application logs",
    description:
      "All services must log in structured JSON format with correlation IDs.",
    tags: "Logging, Observability, Backend",
    attachments: null,
    architectureIds: [109, 117],
    productIds: [15, 30],
  },
  {
    id: 22,
    groupId: 11,
    importance: "SHOULD",
    title: "Central log aggregation",
    description:
      "All logs should be aggregated in a central logging platform.",
    tags: "Logging, Observability, Performance",
    attachments: null,
    architectureIds: [109],
    productIds: [15, 30],
  },

  // GROUP 12 – API latency (bara MUST)
  {
    id: 23,
    groupId: 12,
    importance: "MUST",
    title: "API gateway p95 latency under 300 ms",
    description:
      "For core banking APIs, p95 latency must be below 300 ms under normal load.",
    tags: "Performance, Backend, API, Infrastructure",
    attachments: null,
    architectureIds: [110, 120],
    productIds: [13, 35],
  },

  // GROUP 13 – Rate limiting (MUST+SHOULD, ingen COULD)
  {
    id: 24,
    groupId: 13,
    importance: "MUST",
    title: "Rate limiting for public APIs",
    description:
      "Protect public APIs with per-client rate limiting and burst control.",
    tags: "Security, API, Infrastructure, Performance",
    attachments: null,
    architectureIds: [110],
    productIds: [13, 35],
  },
  {
    id: 25,
    groupId: 13,
    importance: "SHOULD",
    title: "Per-endpoint quotas with dashboards",
    description:
      "Expose quota consumption per endpoint to internal dashboards.",
    tags: "API, Analytics, Admin",
    attachments: null,
    architectureIds: [110, 108],
    productIds: [13, 35],
  },

  // GROUP 14 – Accessibility (bara MUST)
  {
    id: 26,
    groupId: 14,
    importance: "MUST",
    title: "WCAG AA compliance for public web",
    description:
      "Public web pages must meet WCAG 2.1 AA for key customer flows.",
    tags: "Accessibility, UX, Web",
    attachments: null,
    architectureIds: [111],
    productIds: [3, 4],
  },

  // GROUP 15 – Consent (MUST+COULD, ingen SHOULD)
  {
    id: 27,
    groupId: 15,
    importance: "MUST",
    title: "Customer can revoke consents",
    description:
      "Customers can view and revoke PSD2/Open Banking consents.",
    tags: "Compliance, Security, UX, API",
    attachments: null,
    architectureIds: [114],
    productIds: [24, 33],
  },
  {
    id: 28,
    groupId: 15,
    importance: "COULD",
    title: "Consent change notifications",
    description:
      "Notify customer when consent scopes change or are revoked.",
    tags: "Notifications, Compliance, Security",
    attachments: null,
    architectureIds: [114, 104],
    productIds: [24, 33],
  },

  // GROUP 16 – Feature flags (bara MUST)
  {
    id: 29,
    groupId: 16,
    importance: "MUST",
    title: "Kill-switch for risky releases",
    description:
      "All critical flows must support instant kill-switch rollback via feature flags.",
    tags: "Infrastructure, Performance, Backend",
    attachments: null,
    architectureIds: [115],
    productIds: [31, 1, 2, 3],
  },

  // GROUP 17 – Search (MUST+SHOULD+COULD)
  {
    id: 30,
    groupId: 17,
    importance: "MUST",
    title: "Customer search in admin returns within 1s",
    description:
      "Admin customer search should return results in under 1 second for common queries.",
    tags: "Search, Admin, Performance",
    attachments: null,
    architectureIds: [119],
    productIds: [28, 4, 3],
  },
  {
    id: 31,
    groupId: 17,
    importance: "SHOULD",
    title: "Search supports partial matches and synonyms",
    description:
      "Support partial queries, synonyms and typo tolerance.",
    tags: "Search, UX, Analytics",
    attachments: null,
    architectureIds: [119],
    productIds: [28, 4, 3],
  },
  {
    id: 32,
    groupId: 17,
    importance: "COULD",
    title: "Search relevance tuning UI",
    description:
      "Provide internal UI to tune relevance and boosting rules.",
    tags: "Search, Admin, UX",
    attachments: null,
    architectureIds: [119, 106],
    productIds: [28, 4, 3],
  },

  // GROUP 18 – Reporting (MUST+SHOULD, ingen COULD)
  {
    id: 33,
    groupId: 18,
    importance: "MUST",
    title: "Daily regulatory export",
    description:
      "Generate daily export files for regulatory reporting in CSV format.",
    tags: "Reporting, Compliance, Backend, Data",
    attachments: null,
    architectureIds: [108, 117],
    productIds: [11, 29],
  },
  {
    id: 34,
    groupId: 18,
    importance: "SHOULD",
    title: "Self-service reporting dashboard",
    description:
      "Provide a configurable dashboard for internal reporting users.",
    tags: "Reporting, UX, Web, Analytics",
    attachments: null,
    architectureIds: [108],
    productIds: [11, 29],
  },

  // GROUP 19 – Audit trail (bara MUST)
  {
    id: 35,
    groupId: 19,
    importance: "MUST",
    title: "Audit trail for admin actions",
    description:
      "All admin actions must be recorded in an append-only audit trail.",
    tags: "Compliance, Security, Logging, Admin",
    attachments: null,
    architectureIds: [117, 106],
    productIds: [32, 15],
  },

  // GROUP 20 – FX (MUST+COULD, ingen SHOULD)
  {
    id: 36,
    groupId: 20,
    importance: "MUST",
    title: "FX conversion quote and confirmation",
    description:
      "Show FX quote, fees and final amount before confirming conversion.",
    tags: "Payments, Compliance, UX",
    attachments: null,
    architectureIds: [103],
    productIds: [22, 3, 1, 2, 19, 13],
  },
  {
    id: 37,
    groupId: 20,
    importance: "COULD",
    title: "FX rate alerts",
    description:
      "Users can set FX rate alerts for target thresholds.",
    tags: "Notifications, UX, Analytics",
    attachments: null,
    architectureIds: [104],
    productIds: [22, 10, 16],
  },

  // GROUP 21 – Savings goals (bara MUST)
  {
    id: 38,
    groupId: 21,
    importance: "MUST",
    title: "Create savings goal with monthly target",
    description:
      "Users can create a savings goal with a monthly contribution target.",
    tags: "UX, Mobile, Web",
    attachments: null,
    architectureIds: [115],
    productIds: [20, 1, 2, 3],
  },

  // GROUP 22 – Standing orders (MUST+SHOULD, ingen COULD)
  {
    id: 39,
    groupId: 22,
    importance: "MUST",
    title: "Create standing order",
    description:
      "Users can create standing orders with start date and recurrence.",
    tags: "Payments, UX, Compliance",
    attachments: null,
    architectureIds: [103],
    productIds: [21, 19, 1, 2, 3, 13],
  },
  {
    id: 40,
    groupId: 22,
    importance: "SHOULD",
    title: "Pause and resume standing order",
    description:
      "Users can pause and resume standing orders without deleting them.",
    tags: "Payments, UX",
    attachments: null,
    architectureIds: [103],
    productIds: [21, 19, 1, 2, 3, 13],
  },

  // GROUP 23 – Core integration (bara MUST)
  {
    id: 41,
    groupId: 23,
    importance: "MUST",
    title: "Circuit breaker on core banking calls",
    description:
      "Use circuit breakers and retries with jitter for core banking dependencies.",
    tags: "Core, Infrastructure, Performance, Backend",
    attachments: null,
    architectureIds: [120],
    productIds: [26, 13],
  },

  // GROUP 24 – CDP (MUST+COULD, ingen SHOULD)
  {
    id: 42,
    groupId: 24,
    importance: "MUST",
    title: "Unified customer profile available to analytics",
    description:
      "Expose unified customer profile events for analytics and reporting.",
    tags: "Data, Analytics, Compliance",
    attachments: null,
    architectureIds: [116],
    productIds: [27, 16, 29],
  },
  {
    id: 43,
    groupId: 24,
    importance: "COULD",
    title: "Customer segmentation rules",
    description:
      "Support segmentation rules for targeted insights and campaigns.",
    tags: "Analytics, Data",
    attachments: null,
    architectureIds: [116],
    productIds: [27, 16, 29],
  },
];
