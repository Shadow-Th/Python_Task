# Identifying Business Data Sources in an E-Commerce Enterprise

This document identifies key business data sources in an e-commerce enterprise and explains their role in operations and business analysis.

---

## 1. Core Business Operations
* **User Registration:** Initial customer registration.
* **Product Listing:** Products listed by sellers or admins.
* **Order Placement:** The bridge between intent and transaction.
* **Payment:** Financial payment with security.
* **Delivery:** Logistics.
* **Feedback:** Post-purchase analysis.
* **User Behavior:** Interaction tracking.
* **Log Data:** Monitoring.

---

## 2. Data Entity Breakdown

### User Registration
* **Fields:** Username, Name, Email, Contact Number, Address Details.

### Product Listing
* **Fields:** Product ID, Name, Description, Category, Brand, Price, Stock Quantity, Seller Details, Ratings.

### Order Placement
* **Fields:** Order ID, User ID, Quantity, Item Price, Total Amount, GST, Other Taxes, Order Status (Placed/Shipped/Delivered).

### Payment & Logistics
* **Payment:** Payment ID, Mode (UPI/Card/COD), Status (Success/Fail), Transaction Ref, Timestamp.
* **Delivery:** Delivery ID, Tracking Number, Partner Name, Estimated Deleivery Date.

### Feedback & Behavior
* **Reviews:** Ratings, Text, Images, Timestamp.
* **Behavior:** Page views, Product Clicks, Search Queries, Time spent on page.

---

## 3. Data Type Classification

| Data Category | Data Format | Type |
| :--- | :--- | :--- |
| **User/Order/Product** | CSV, SQL Tables | **Structured** |
| **Payment/Behavior** | JSON, Log Files | **Semi-Structured** |
| **Review Text** | TXT, JSON Field | **Unstructured** |
| **Images** | JPG, PNG, WEBP | **Unstructured** |



---

## 4. Operational vs. Analytical Data

### Operational Data (Real-time)
*Supports day-to-day business operations and live transactions.*
* **Examples:** New orders, Stock updates, Login events, Payment success.

### Analytical Data (Decision-making)
*Used for long-term reporting, forecasting, and strategy.*
* **Examples:** Daily sales reports, Monthly revenue trends, Top-selling products, Churn prediction.



---

## 5. Business Value Mapping

| Data Source | Business Value |
| :--- | :--- |
| **Purchase History** | Personalized offers and recommendations. |
| **Click Behavior** | UI/UX improvements. |
| **Customer Reviews** | Product improvement and brand sentiment. |
| **Sales Trends** | Financial forecasting and planning. |
| **Stock Data** | Optimized inventory management. |

