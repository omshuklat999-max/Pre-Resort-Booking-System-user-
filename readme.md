# Coupon & Reward Redemption System

This document outlines the specifications, API architecture, and database logic for the voucher and promo code redemption module.

## 1. Database Schema

### `coupons` Table
Stores the definition and constraints of the promo codes.

| Column Name | Data Type | Description |
| :--- | :--- | :--- |
| `id` | INT (PK) | Unique identifier for the coupon |
| `code` | VARCHAR(25) | Unique alphanumeric code (e.g., `WELCOME50`) |
| `discount_type` | ENUM | Type of reward: `percentage` or `fixed_amount` |
| `value` | DECIMAL(10,2)| The worth of the coupon |
| `max_redemptions`| INT | Total number of times this code can be used globally |
| `expiry_date` | TIMESTAMP | Date and time when the code becomes invalid |

### `redemptions` Table
Tracks user-specific usage of coupons to prevent double-spending.

| Column Name | Data Type | Description |
| :--- | :--- | :--- |
| `id` | INT (PK) | Unique transaction ID |
| `user_id` | INT (FK) | ID of the user redeeming the code |
| `coupon_id` | INT (FK) | ID of the coupon being used |
| `redeemed_at` | TIMESTAMP | Exact timestamp of execution |

---

## 2. API Endpoints

### Post Redemption Request
Validates and applies a code to a user's account.

*   **URL:** `/api/v1/redeem`
*   **Method:** `POST`
*   **Headers:** `Content-Type: application/json`

**Request Body:**
```json
{
  "user_id": 1024,
  "promo_code": "WELCOME50"
}