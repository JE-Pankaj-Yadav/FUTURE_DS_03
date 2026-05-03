# 📊 Marketing Funnel & Conversion Analysis Dashboard

## 📌 Project Overview

This project analyzes user behavior in an e-commerce environment to understand how users move through the **marketing funnel**:

**View → Cart → Purchase**

The goal is to identify **drop-off points**, measure **conversion rates**, and provide **actionable insights** to improve business performance.

---

## 🎯 Objectives

* Analyze user journey across funnel stages
* Calculate conversion rates
* Identify major drop-off points
* Evaluate category performance
* Provide data-driven business recommendations

---

## 📁 Dataset

* Source: E-commerce User Behavior Dataset (Kaggle)
* Data includes:

  * Event type (view, cart, purchase)
  * Product details
  * User session information
  * Timestamp data

---

## 🧹 Data Cleaning & Preparation

Steps performed:

* Converted data types (datetime, numeric)
* Handled missing values (important columns only)
* Removed duplicates
* Filtered valid events (view, cart, purchase)
* Created new features:

  * Date
  * Month
  * Hour

---

## 📊 Funnel Analysis

### 🔹 Total Events

* **Views:** ~1,011,124
* **Cart:** ~18,744
* **Purchase:** ~18,707

---

### 🔹 Conversion Rates

* **View → Cart:** 1.85%
* **Cart → Purchase:** 99.80%
* **Overall Conversion:** 1.85%

---

### 🔹 Drop-off Analysis

* **View → Cart Drop-off:** ~98% ❗
* **Cart → Purchase Drop-off:** ~0.2% ✅

---

## 📈 Dashboard Features (Power BI)

* KPI Cards (Views, Cart, Purchase)
* Funnel Chart (User Journey)
* Line Chart (Purchase Trend by Hour)
* Clustered Column Chart (Top Categories)
* Interactive Filters (Brand, Event Type)
* Key Insights Section

---

## 🔍 Key Insights

* Majority of users drop at the **View → Cart stage (~98%)**
* **Cart → Purchase conversion is extremely high (~99.8%)**
* Indicates strong purchase intent once users engage
* A few categories contribute most of the sales
* Peak purchase activity occurs at specific hours

---

## Dataset
The dataset is too large to upload on GitHub.
You can download it from:
https://www.kaggle.com/datasets/mkechinov/ecommerce-behavior-data-from-multi-category-store

---

## 💡 Business Recommendations

* Improve product pages (images, descriptions, UI/UX)
* Add reviews and ratings to build trust
* Provide discounts or offers to increase cart conversion
* Retarget users who viewed but did not add to cart
* Focus marketing efforts on high-performing categories

---

## 🛠️ Tools & Technologies

* Python (Pandas, NumPy, Matplotlib)
* Power BI (Dashboard & Visualization)
* VS Code / Jupyter Notebook

---

## 🚀 Project Outcome

This project demonstrates how data can be used to:

* Identify business problems
* Improve conversion rates
* Support data-driven decision making

---

## 📢 Future Improvements

* Add user segmentation analysis
* Analyze campaign/channel performance
* Build predictive models for conversion

---

## 🔗 Connect With Me

If you found this project useful, feel free to connect and share feedback!

---

⭐ **If you like this project, don’t forget to star the repository!**
