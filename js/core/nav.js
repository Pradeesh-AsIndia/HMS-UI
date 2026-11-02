// @ts-check
/**
 * Sidebar menu for the whole app – ENTRY screens only (spec §3.1 of the Front Desk specification, brief Part C1).
 * One definition, used by docs/tools/stamp-static-pages.mjs (static pages) and js/core/shell.js (the few JavaScript pages),
 * so the menu is identical everywhere. Action screens (check-in, folio, reservation details …) are never listed here:
 * they open from buttons and highlight their entry screen through PARENT.
 *
 * @typedef {{ code: string, label: string, icon: string, href?: string }} NavItem
 * @typedef {{ id: string, label: string, items: NavItem[] }} NavGroup
 */

/** @type {NavGroup[]} */
export const NAV = [
  { id: "home", label: "Home", items: [
    { code: "CM-06", label: "Home Launcher", icon: "home" },
  ] },
  { id: "front-desk", label: "Front Desk", items: [
    { code: "FD-01", label: "Home", icon: "layout-dashboard" },
    { code: "FD-02", label: "Arrivals", icon: "log-in" },
    { code: "FD-06", label: "Room Board", icon: "door" },
    { code: "FD-07", label: "In-house", icon: "bed" },
    { code: "FD-14", label: "Departures", icon: "log-out" },
    { code: "FD-32", label: "House Status", icon: "gauge" },
    { code: "FD-20", label: "Form III Register", icon: "id-card" },
    { code: "FD-27", label: "Log Book", icon: "book-open" },
  ] },
  { id: "guest-services", label: "Guest Services", items: [
    { code: "FD-11", label: "Requests & Complaints", icon: "message-square" },
    { code: "FD-12", label: "Messages & Wake-up", icon: "bell-ring" },
    { code: "FD-28", label: "Traces", icon: "clipboard-list" },
    { code: "FD-30", label: "Concierge & Services", icon: "car" },
    { code: "FD-31", label: "Loyalty Desk", icon: "star" },
    { code: "FD-38", label: "Guest Communication", icon: "send" },
    { code: "FD-23", label: "Lost & Found", icon: "search" },
    { code: "FD-24", label: "Left Luggage", icon: "luggage" },
    { code: "FD-25", label: "Lockers", icon: "lock" },
    { code: "FD-26", label: "Visitor Register", icon: "users" },
  ] },
  { id: "cashier", label: "Cashier & Billing", items: [
    { code: "FD-18", label: "Cashier Shift", icon: "wallet" },
    { code: "FD-36", label: "Cash Book", icon: "banknote" },
    { code: "FD-19", label: "Foreign Exchange", icon: "coins" },
    { code: "FD-16", label: "Invoices & Credit Notes", icon: "receipt" },
    { code: "FD-17", label: "Company Billing", icon: "building" },
    { code: "FD-33", label: "Paymaster", icon: "briefcase" },
    { code: "FD-34", label: "Folio History", icon: "history" },
    { code: "FD-35", label: "Advance Deposits", icon: "credit-card" },
  ] },
  { id: "night-audit", label: "Night Audit", items: [
    { code: "FD-21", label: "Night Audit Console", icon: "moon" },
    { code: "FD-37", label: "Account Posting", icon: "send" },
  ] },
  { id: "fd-reports", label: "Reports", items: [
    { code: "FD-22", label: "Front Desk Reports", icon: "bar-chart" },
  ] },
  { id: "reservations", label: "Reservations", items: [
    { code: "RS-01", label: "Dashboard", icon: "layout-dashboard" },
    { code: "RS-06", label: "Reservations", icon: "list" },
    { code: "RS-04", label: "Availability", icon: "search" },
    { code: "RS-17", label: "Room Calendar", icon: "calendar" },
    { code: "RS-24", label: "Service View", icon: "utensils" },
    { code: "RS-03", label: "Enquiries", icon: "inbox" },
    { code: "RS-14", label: "Groups", icon: "users" },
    { code: "RS-16", label: "Waitlist", icon: "clock" },
    { code: "RS-23", label: "Channel Queue", icon: "refresh" },
    { code: "RS-20", label: "Approvals", icon: "shield-check" },
    { code: "RS-18", label: "Guests", icon: "user" },
    { code: "RS-19", label: "Corporate", icon: "building-2" },
    { code: "RS-21", label: "Reports", icon: "bar-chart" },
  ] },
  { id: "setup", label: "Setup", items: [
    { code: "RSS-01", label: "Reservation Setup", icon: "clipboard-check" },
    { code: "FDS-01", label: "Front Desk Setup", icon: "sliders" },
    { code: "HKS-01", label: "Housekeeping Setup", icon: "broom", href: "/housekeeping-setup/hks-01-housekeeping-setup-home/" },
    { code: "LAS-01", label: "Laundry Setup", icon: "layers", href: "/laundry-setup/las-01-laundry-setup-home/" },
    { code: "MBS-01", label: "Minibar Setup", icon: "minibar", href: "/minibar-setup/mbs-01-minibar-setup-home/" },
    { code: "LNS-01", label: "Linen Setup", icon: "bed", href: "/linen-and-amenities-setup/lns-01-linen-and-amenities-setup-home/" },
    { code: "LFS-01", label: "Lost & Found Setup", icon: "archive", href: "/lost-and-found-setup/lfs-01-lost-and-found-setup-home/" },
    { code: "MTS-01", label: "Engineering Setup", icon: "wrench", href: "/engineering-setup/mts-01-engineering-setup-home/" },
    { code: "RTS-01", label: "Restaurant POS Setup", icon: "utensils", href: "/restaurant-pos-setup/rts-01-pos-setup-home/" },
    { code: "KTS-01", label: "Kitchen Display Setup", icon: "monitor", href: "/kitchen-display-setup/kts-01-stations-and-screens/" },
    { code: "BQS-01", label: "Banquets Setup", icon: "calendar-range", href: "/banquets-and-events-setup/bqs-01-venues-and-set-ups/" },
  ] },
  { id: "housekeeping", label: "Housekeeping", items: [
    { code: "HK-01", label: "Dashboard", icon: "layout-dashboard", href: "/housekeeping/hk-01-housekeeping-dashboard/" },
    { code: "HK-02", label: "Room Status", icon: "door", href: "/housekeeping/hk-02-room-status-board/" },
    { code: "HK-04", label: "Allocation", icon: "users", href: "/housekeeping/hk-04-room-allocation/" },
    { code: "HK-08", label: "Inspection", icon: "clipboard-check", href: "/housekeeping/hk-08-inspection-queue/" },
    { code: "HK-10", label: "Discrepancies", icon: "alert", href: "/housekeeping/hk-10-room-discrepancies/" },
    { code: "HK-11", label: "Out of Order", icon: "wrench", href: "/housekeeping/hk-11-out-of-order-out-of-service/" },
    { code: "HK-12", label: "Guest Service", icon: "bell-ring", href: "/housekeeping/hk-12-guest-service-status/" },
    { code: "HK-15", label: "Public Areas", icon: "map-pin", href: "/housekeeping/hk-15-public-area-cleaning/" },
    { code: "HK-16", label: "Deep Cleaning", icon: "broom", href: "/housekeeping/hk-16-deep-cleaning-and-projects/" },
    { code: "HK-17", label: "Requests", icon: "message-square", href: "/housekeeping/hk-17-housekeeping-requests/" },
    { code: "HK-18", label: "Planning", icon: "calendar-range", href: "/housekeeping/hk-18-occupancy-and-staffing-forecast/" },
    { code: "HK-19", label: "Log Book", icon: "book-open", href: "/housekeeping/hk-19-log-book-and-handover/" },
    { code: "HK-21", label: "Reports", icon: "bar-chart", href: "/housekeeping/hk-21-housekeeping-reports/" },
  ] },
  { id: "laundry", label: "Laundry", items: [
    { code: "LA-01", label: "Dashboard", icon: "layout-dashboard", href: "/laundry/la-01-laundry-dashboard/" },
    { code: "LA-02", label: "Guest Laundry", icon: "package", href: "/laundry/la-02-guest-laundry-orders/" },
    { code: "LA-04", label: "Production", icon: "layers", href: "/laundry/la-04-production-board/" },
    { code: "LA-05", label: "Delivery", icon: "send", href: "/laundry/la-05-delivery-and-billing/" },
    { code: "LA-06", label: "House Linen", icon: "bed", href: "/laundry/la-06-house-linen-exchange/" },
    { code: "LA-08", label: "Vendor Laundry", icon: "building-2", href: "/laundry/la-08-vendor-laundry-challans/" },
    { code: "LA-09", label: "Uniforms", icon: "id-card", href: "/laundry/la-09-uniform-exchange/" },
    { code: "LA-10", label: "Machines", icon: "gauge", href: "/laundry/la-10-machines-and-run-log/" },
    { code: "LA-11", label: "Reports", icon: "bar-chart", href: "/laundry/la-11-laundry-reports/" },
  ] },
  { id: "minibar", label: "Minibar", items: [
    { code: "MB-01", label: "Dashboard", icon: "layout-dashboard", href: "/minibar/mb-01-minibar-dashboard/" },
    { code: "MB-02", label: "Rooms", icon: "door", href: "/minibar/mb-02-room-minibar-status/" },
    { code: "MB-03", label: "Posting Queue", icon: "receipt", href: "/minibar/mb-03-posting-queue/" },
    { code: "MB-04", label: "Replenishment", icon: "refresh", href: "/minibar/mb-04-replenishment/" },
    { code: "MB-05", label: "Minibar Store", icon: "archive", href: "/minibar/mb-05-minibar-store-and-cart-stock/" },
    { code: "MB-06", label: "Expiry", icon: "clock", href: "/minibar/mb-06-expiry-tracking/" },
    { code: "MB-07", label: "Locks", icon: "lock", href: "/minibar/mb-07-locked-and-alcohol-free-rooms/" },
    { code: "MB-08", label: "Stock Count", icon: "clipboard-list", href: "/minibar/mb-08-minibar-stock-count/" },
    { code: "MB-09", label: "Reports", icon: "bar-chart", href: "/minibar/mb-09-minibar-reports/" },
  ] },
  { id: "linen", label: "Linen", items: [
    { code: "LN-01", label: "Dashboard", icon: "layout-dashboard", href: "/linen-and-amenities/ln-01-linen-and-amenities-dashboard/" },
    { code: "LN-02", label: "Stock", icon: "layers", href: "/linen-and-amenities/ln-02-stock-by-location/" },
    { code: "LN-03", label: "Pantry Issue", icon: "send", href: "/linen-and-amenities/ln-03-pantry-par-issue/" },
    { code: "LN-04", label: "Amenities", icon: "gift", href: "/linen-and-amenities/ln-04-amenity-issues/" },
    { code: "LN-05", label: "Discard", icon: "file-minus", href: "/linen-and-amenities/ln-05-linen-discard/" },
    { code: "LN-06", label: "Counts", icon: "clipboard-list", href: "/linen-and-amenities/ln-06-physical-count/" },
    { code: "LN-07", label: "Par & Reorder", icon: "gauge", href: "/linen-and-amenities/ln-07-par-monitor-and-reorder/" },
    { code: "LN-08", label: "Requisitions", icon: "inbox", href: "/linen-and-amenities/ln-08-store-requisitions/" },
    { code: "LN-09", label: "Consumption", icon: "bar-chart", href: "/linen-and-amenities/ln-09-amenity-consumption/" },
    { code: "LN-10", label: "Uniform Room", icon: "id-card", href: "/linen-and-amenities/ln-10-uniform-room/" },
    { code: "LN-11", label: "Reports", icon: "file-text", href: "/linen-and-amenities/ln-11-linen-and-amenities-reports/" },
  ] },
  { id: "lostfound", label: "Lost & Found", items: [
    { code: "LF-01", label: "Dashboard", icon: "layout-dashboard", href: "/lost-and-found/lf-01-lost-and-found-dashboard/" },
    { code: "LF-02", label: "Found Items", icon: "archive", href: "/lost-and-found/lf-02-found-items-register/" },
    { code: "LF-04", label: "Lost Reports", icon: "message-square", href: "/lost-and-found/lf-04-lost-reports/" },
    { code: "LF-05", label: "Matching", icon: "link", href: "/lost-and-found/lf-05-matching/" },
    { code: "LF-06", label: "Storage", icon: "layers", href: "/lost-and-found/lf-06-storage-and-locations/" },
    { code: "LF-07", label: "Disposal", icon: "file-minus", href: "/lost-and-found/lf-07-disposal/" },
    { code: "LF-08", label: "Safe Log", icon: "lock", href: "/lost-and-found/lf-08-valuables-safe-log/" },
    { code: "LF-09", label: "Reports", icon: "file-text", href: "/lost-and-found/lf-09-lost-and-found-reports/" },
  ] },
  { id: "engineering", label: "Engineering", items: [
    { code: "MT-01", label: "Dashboard", icon: "layout-dashboard", href: "/engineering-and-maintenance/mt-01-engineering-dashboard/" },
    { code: "MT-02", label: "Work Queue", icon: "columns", href: "/engineering-and-maintenance/mt-02-work-queue/" },
    { code: "MT-14", label: "My Jobs", icon: "smartphone", href: "/engineering-and-maintenance/mt-14-technician-my-jobs/" },
    { code: "MT-04", label: "Work Orders", icon: "clipboard-list", href: "/engineering-and-maintenance/mt-04-work-orders/" },
    { code: "MT-05", label: "Preventive", icon: "calendar", href: "/engineering-and-maintenance/mt-05-preventive-maintenance-calendar/" },
    { code: "MT-06", label: "Room PM", icon: "bed", href: "/engineering-and-maintenance/mt-06-guest-room-pm/" },
    { code: "MT-07", label: "Assets", icon: "wrench", href: "/engineering-and-maintenance/mt-07-asset-register/" },
    { code: "MT-09", label: "Meters", icon: "gauge", href: "/engineering-and-maintenance/mt-09-utility-meter-readings/" },
    { code: "MT-10", label: "Contracts", icon: "briefcase", href: "/engineering-and-maintenance/mt-10-contractors-and-amc/" },
    { code: "MT-11", label: "Compliance", icon: "shield-check", href: "/engineering-and-maintenance/mt-11-statutory-compliance-register/" },
    { code: "MT-12", label: "Shift Log", icon: "book-open", href: "/engineering-and-maintenance/mt-12-engineering-shift-log/" },
    { code: "MT-13", label: "Reports", icon: "file-text", href: "/engineering-and-maintenance/mt-13-engineering-reports/" },
  ] },
  { id: "restaurant", label: "Restaurant", items: [
    { code: "RT-01", label: "POS Home", icon: "home", href: "/restaurant-pos/rt-01-pos-home/" },
    { code: "RT-02", label: "Tables", icon: "layout-dashboard", href: "/restaurant-pos/rt-02-table-layout/" },
    { code: "RT-03", label: "Order", icon: "utensils", href: "/restaurant-pos/rt-03-order-entry/" },
    { code: "RT-05", label: "Bills", icon: "receipt", href: "/restaurant-pos/rt-05-bill-and-settlement/" },
    { code: "RT-06", label: "Room Service", icon: "bell-ring", href: "/restaurant-pos/rt-06-room-service-orders/" },
    { code: "RT-07", label: "Takeaway", icon: "package", href: "/restaurant-pos/rt-07-takeaway-counter-order/" },
    { code: "RT-08", label: "Table Booking", icon: "calendar", href: "/restaurant-pos/rt-08-table-booking/" },
    { code: "RT-09", label: "Open Checks", icon: "clipboard-list", href: "/restaurant-pos/rt-09-open-checks/" },
    { code: "RT-10", label: "Day Close", icon: "lock", href: "/restaurant-pos/rt-10-day-close/" },
    { code: "RT-11", label: "Reports", icon: "file-text", href: "/restaurant-pos/rt-11-outlet-reports/" },
  ] },
  { id: "kitchen", label: "Kitchen", items: [
    { code: "KT-02", label: "Station", icon: "monitor", href: "/kitchen-display/kt-02-station-display/" },
    { code: "KT-03", label: "Expo", icon: "check-circle", href: "/kitchen-display/kt-03-expo-pass-display/" },
    { code: "KT-04", label: "All-day", icon: "list", href: "/kitchen-display/kt-04-all-day-count/" },
    { code: "KT-05", label: "Availability", icon: "x-circle", href: "/kitchen-display/kt-05-item-availability/" },
    { code: "KT-06", label: "Banquet Production", icon: "users", href: "/kitchen-display/kt-06-banquet-production-list/" },
    { code: "KT-07", label: "Recall", icon: "undo", href: "/kitchen-display/kt-07-recall/" },
    { code: "KT-08", label: "Reports", icon: "bar-chart", href: "/kitchen-display/kt-08-kitchen-performance/" },
  ] },
  { id: "banquets", label: "Banquets", items: [
    { code: "BQ-01", label: "Dashboard", icon: "layout-dashboard", href: "/banquets-and-events/bq-01-banquet-dashboard/" },
    { code: "BQ-02", label: "Enquiries", icon: "inbox", href: "/banquets-and-events/bq-02-enquiries/" },
    { code: "BQ-03", label: "Diary", icon: "calendar-range", href: "/banquets-and-events/bq-03-venue-diary/" },
    { code: "BQ-04", label: "Bookings", icon: "list", href: "/banquets-and-events/bq-04-event-bookings/" },
    { code: "BQ-06", label: "BEO", icon: "clipboard-list", href: "/banquets-and-events/bq-06-banquet-event-orders/" },
    { code: "BQ-07", label: "Event Day", icon: "clipboard-check", href: "/banquets-and-events/bq-07-event-day-sheet/" },
    { code: "BQ-08", label: "Billing", icon: "receipt", href: "/banquets-and-events/bq-08-banquet-billing/" },
    { code: "BQ-09", label: "Reports", icon: "bar-chart", href: "/banquets-and-events/bq-09-banquet-reports/" },
  ] },
  { id: "tools", label: "Tools", items: [
    { code: "CM-03", label: "Address Book", icon: "book-open" },
    { code: "CM-04", label: "Help & Support", icon: "help" },
  ] },
];

/**
 * Which sidebar item to highlight on a screen that is not in the sidebar.
 * Any RSS-nn → RSS-01 and FDS-nn → FDS-01 are handled by navParent() without listing them here.
 * @type {Record<string, string>}
 */
export const PARENT = {
  "RS-02": "RS-03", "RS-05": "RS-06", "RS-07": "RS-06", "RS-08": "RS-06", "RS-09": "RS-06", "RS-10": "RS-06", "RS-11": "RS-06",
  "RS-12": "RS-06", "RS-13": "RS-06", "RS-15": "RS-14",
  "CM-02": "", "CM-05": "",
  "FD-03": "FD-02", "FD-04": "FD-02", "FD-05": "FD-02", "FD-29": "FD-02",
  "FD-08": "FD-07", "FD-09": "FD-07", "FD-10": "FD-07", "FD-13": "FD-07",
  "FD-15": "FD-14",
  "LA-03": "LA-02", "LA-07": "LA-06",
};

/** @param {string} code  e.g. "FD-03-2" or "RSS-04" → code of the sidebar item to highlight ("" = none) */
export function navParent(code) {
  const main = code.replace(/^((?:FD|FDS|BQS|BQ|KTS|KT|RTS|RT|MTS|MT|LFS|LF|LNS|LN|HKS|HK|LAS|LA|MBS|MB|RSS|RS|CM)-\d+)(?:-.*|[a-z])?$/, "$1");
  if (NAV.some((g) => g.items.some((i) => i.code === main))) return main;
  if (main in PARENT) return PARENT[main];
  if (main.startsWith("RSS-")) return "RSS-01";
  if (main.startsWith("FDS-")) return "FDS-01";
  if (main.startsWith("HKS-")) return "HKS-01";
  if (main.startsWith("LAS-")) return "LAS-01";
  if (main.startsWith("MBS-")) return "MBS-01";
  if (main.startsWith("LNS-")) return "LNS-01";
  if (main.startsWith("LFS-")) return "LFS-01";
  if (main.startsWith("MTS-")) return "MTS-01";
  if (main.startsWith("RTS-")) return "RTS-01";
  if (main.startsWith("KTS-")) return "KTS-01";
  if (main.startsWith("BQS-")) return "BQS-01";
  if (main.startsWith("HK-")) return "HK-01";
  if (main.startsWith("LA-")) return "LA-01";
  if (main.startsWith("MB-")) return "MB-01";
  if (main.startsWith("LN-")) return "LN-01";
  if (main.startsWith("LF-")) return "LF-01";
  if (main.startsWith("MT-")) return "MT-01";
  if (main.startsWith("RT-")) return "RT-01";
  if (main.startsWith("KT-")) return "KT-02";
  if (main.startsWith("BQ-")) return main === "BQ-05" ? "BQ-04" : main;
  return "";
}

/** The group that holds the item to highlight (used to open that group first). @param {string} code */
export function navGroupOf(code) {
  const p = navParent(code);
  return NAV.find((g) => g.items.some((i) => i.code === p))?.id ?? "";
}

/** Items of the top-bar “+ New” menu (spec §3.1). */
export const NEW_MENU = [
  { code: "RS-05", label: "New Reservation", icon: "plus-circle" },
  { code: "RS-02", label: "New Enquiry", icon: "message-square" },
  { code: "FD-04", label: "Walk-in", icon: "log-in" },
  { code: "FD-P20", label: "New Request", icon: "bell-ring", href: "/front-desk/fd-11-requests-complaints/#FD-P20" },
];
