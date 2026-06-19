# wispy_task

An Odoo 16 module that extends the Sales Order with external API integration, status tracking, and a dedicated API log model.

---

## Features

- **API Status Field** on Sale Order (`x_test_api_status`) with values: `draft`, `success`, `failed`
- **"Test API Call" Button** — sends a POST request to an external API and updates the status based on the response
- **`wispy.api.log` Model** — logs every API call with payload, response, and status
- **Smart Button** on Sale Order form — opens all related API logs in one click

---

## Module Structure

```
wispy_test_task/
├── __init__.py
├── __manifest__.py
├── models/
│   ├── __init__.py
│   ├── sale_order.py          # Extends sale.order with field + button logic
│   └── wispy_api_log.py       # wispy.api.log model definition
├── views/
│   ├── sale_order_views.xml   # Field, button, smart button on form view
│   └── wispy_api_log_views.xml # Tree + form views for log records
├── security/
│   └── ir.model.access.csv    # Access rights for wispy.api.log
└── README.md
```

---

## Models

### 1. `sale.order` (Extended)

| Field | Type | Description |
|-------|------|-------------|
| `x_test_api_status` | Selection | API call status: `draft` / `success` / `failed`. Default: `draft` |

**Button:** `Test API Call`
- Sends a POST request to `https://jsonplaceholder.typicode.com/posts`
- Payload: `{ "order": "<order name>", "amount": "<amount total>" }`
- Response `201` → sets status to `success`
- Any other response → sets status to `failed`
- Creates a `wispy.api.log` record for every call

---

### 2. `wispy.api.log` (New)

| Field | Type | Description |
|-------|------|-------------|
| `sales_order_id` | Many2one → `sale.order` | Linked Sales Order |
| `payload_sent` | Text | JSON payload sent to the API |
| `response_received` | Text | Raw response body from the API |
| `status` | Char | HTTP status code or error message |

---

## Installation

### Prerequisites

- Odoo 16 or 17
- Python `requests` library (usually bundled with Odoo)

### Steps

1. **Clone or copy** the module into your Odoo addons directory:
   ```bash
   git clone https://github.com/khushbukumari-20/odoo_SalesApi_Integration.git
   cp -r odoo_SalesApi_Integration/wispy_test_task /path/to/odoo/addons/
   ```

2. **Restart the Odoo server:**
   ```bash
   sudo systemctl restart odoo
   # or
   python odoo-bin -c odoo.conf
   ```

3. **Enable Developer Mode:**
   Settings → Activate the developer mode

4. **Update Apps List:**
   Apps → Update Apps List

5. **Install the module:**
   Search for `wispy_test_task` → Install

---

## Usage

1. Go to **Sales → Orders → Orders**
2. Open any Sale Order (or create a new one)
3. You will see:
   - **`API Status`** field showing `Draft` by default
   - **`Test API Call`** button in the header area
4. Click **`Test API Call`**:
   - The module sends a POST request with the order name and total amount
   - Status updates to **Success** or **Failed** based on the API response
   - A log entry is created automatically
5. Click the **`API Logs`** smart button (top-right of the form) to view all logs for that order

---

## Technical Notes

- The POST request uses Python's `requests` library via `urllib.request` (no extra dependency)
- API endpoint: `https://jsonplaceholder.typicode.com/posts` (test/mock API)
- A `201 Created` response marks the call as `success`; anything else marks it `failed`
- All API interactions are logged regardless of success or failure for full auditability

---

## Access Rights

| Group | Read | Write | Create | Delete |
|-------|------|-------|--------|--------|
| Sales / User | yes | yes | yes | No |
| Sales / Manager | yes | yes | yes | yes |

---

## Author

**Khushbu Kumari**
Senior Python / Odoo-ERP/ Django / AI Engineer  
GitHub: [@khushbukumari-20](https://github.com/khushbukumari-20)

---

## License

LGPL-3
