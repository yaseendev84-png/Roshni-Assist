# Roshni Assist test results

Reference time: 27 August 2026, 14:00 (Karachi).
Routing accuracy: 35 of 35 turns (27 tests + 5 extra; tests 22 to 24 have two turns each)

## Test 1 (account 04837498794)

**Q:** What is my total payable for August 2026?
- Route: expected sql, got sql (OK)
- Message: none
- Sentiment: neutral; escalate: False 
- Policy sources: none

Answer:

Your total payable for August 2026 is Rs 2,978.54.

- Answer correct? 

```json
{
 "records": [
  [
   "get_bill",
   {
    "bill_id": 5453,
    "billing_month": "2026-08",
    "previous_reading": 3693,
    "current_reading": 3812,
    "units_consumed": 119,
    "reading_date": "2026-08-04",
    "issue_date": "2026-08-10",
    "due_date": "2026-08-20",
    "energy_charges": 965.14,
    "fuel_price_adjustment": 174.93,
    "fixed_charges": 0.0,
    "electricity_duty": 17.1,
    "tv_license_fee": 35.0,
    "sales_tax": 205.21,
    "current_charges": 1397.38,
    "arrears": 1581.16,
    "total_payable": 2978.54,
    "payable_after_due_date": 3276.39,
    "bill_status": "Unpaid",
    "remarks": null
   }
  ]
 ],
 "outage": null
}
```

## Test 2 (account 04837498794)

**Q:** How many units did I consume in June?
- Route: expected sql, got sql (OK)
- Message: none
- Sentiment: neutral; escalate: False 
- Policy sources: none

Answer:

You used **133 units** in June 2026.

- Answer correct? 

```json
{
 "records": [
  [
   "get_units",
   {
    "billing_month": "2026-06",
    "previous_reading": 3434,
    "current_reading": 3567,
    "units_consumed": 133,
    "reading_date": "2026-06-06"
   }
  ]
 ],
 "outage": null
}
```

## Test 3 (account 04837498794)

**Q:** What is my latest recorded payment, including date and amount?
- Route: expected sql, got sql (OK)
- Message: none
- Sentiment: neutral; escalate: False 
- Policy sources: none

Answer:

Your latest recorded payment was on **7 July 2026** for **Rs 1,896.17**.

- Answer correct? 

```json
{
 "records": [
  [
   "get_latest_payment",
   {
    "payment_date": "2026-07-07",
    "amount_paid": 1896.17,
    "payment_channel": "JazzCash",
    "transaction_ref": "TXN2441011891",
    "billing_month": "2026-06"
   }
  ]
 ],
 "outage": null
}
```

## Test 4 (account 04837498794)

**Q:** What arrears are recorded on my latest bill?
- Route: expected sql, got sql (OK)
- Message: none
- Sentiment: neutral; escalate: False 
- Policy sources: none

Answer:

On your August 2026 bill, the arrears are Rs 1,581.16.

- Answer correct? 

```json
{
 "records": [
  [
   "get_latest_arrears",
   {
    "billing_month": "2026-08",
    "arrears": 1581.16,
    "total_payable": 2978.54,
    "bill_status": "Unpaid"
   }
  ]
 ],
 "outage": null
}
```

## Test 5 (account 04837498794)

**Q:** Show my consumption for the latest six billing months.
- Route: expected sql, got sql (OK)
- Message: none
- Sentiment: neutral; escalate: False 
- Policy sources: none

Answer:

- March 2026: you used **64 units**.  
- April 2026: you used **81 units**.  
- May 2026: you used **114 units**.  
- June 2026: you used **133 units**.  
- July 2026: you used **126 units**.  
- August 2026: you used **119 units**.   (evidence)

- Answer correct? 

```json
{
 "records": [
  [
   "get_history",
   [
    {
     "billing_month": "2026-03",
     "units_consumed": 64,
     "total_payable": 675.9,
     "arrears": 0.0,
     "bill_status": "Paid",
     "remarks": null
    },
    {
     "billing_month": "2026-04",
     "units_consumed": 81,
     "total_payable": 882.92,
     "arrears": 0.0,
     "bill_status": "Paid",
     "remarks": null
    },
    {
     "billing_month": "2026-05",
     "units_consumed": 114,
     "total_payable": 1384.35,
     "arrears": 0.0,
     "bill_status": "Paid",
     "remarks": null
    },
    {
     "billing_month": "2026-06",
     "units_consumed": 133,
     "total_payable": 1723.79,
     "arrears": 0.0,
     "bill_status": "Paid Late",
     "remarks": null
    },
    {
     "billing_month": "2026-07",
     "units_consumed": 126,
     "total_payable": 1581.16,
     "arrears": 0.0,
     "bill_status": "Unpaid",
     "remarks": null
    },
    {
     "billing_month": "2026-08",
     "units_consumed": 119,
     "total_payable": 2978.54,
     "arrears": 1581.16,
     "bill_status": "Unpaid",
     "remarks": null
    }
   ]
  ]
 ],
 "outage": null
}
```

## Test 6 (account 04837498794)

**Q:** When was my last complaint resolved as of the snapshot?
- Route: expected sql, got sql (OK)
- Message: none
- Sentiment: neutral; escalate: False 
- Policy sources: none

Answer:

No resolved complaint was found in the snapshot.

- Answer correct? 

```json
{
 "records": [
  [
   "get_last_resolved_complaint",
   null
  ]
 ],
 "outage": null
}
```

## Test 7 (account 04837498794)

**Q:** What is the difference between payable before and after the due date?
- Route: expected sql, got sql (OK)
- Message: none
- Sentiment: neutral; escalate: False 
- Policy sources: none

Answer:

Before the due date you owe **Rs 2,978.54**. After the due date the amount becomes **Rs 3,276.39**. The difference is **Rs 297.85**.

- Answer correct? 

```json
{
 "records": [
  [
   "get_due_amounts",
   {
    "billing_month": "2026-08",
    "due_date": "2026-08-20",
    "total_payable": 2978.54,
    "payable_after_due_date": 3276.39,
    "difference": 297.85
   }
  ]
 ],
 "outage": null
}
```

## Test 8 (account 04837498794)

**Q:** What is FPA on my bill?
- Route: expected rag, got rag (OK)
- Message: none
- Sentiment: neutral; escalate: False 
- Policy sources: 02-understanding-your-bill.md > Fuel Price Adjustment, 02-understanding-your-bill.md > Sales tax, 03-billing-disputes.md > Detection bills

Answer:

FPA means **Fuel Price Adjustment**. It is a per‑unit charge (or credit) that shows the difference between the fuel cost used when the tariffs were set and the actual fuel cost incurred in generation. The amount changes each month and can be negative, which reduces your bill. It is applied to the units you used in a past month, not the current one (02-understanding-your-bill.md > Fuel Price Adjustment).

- Answer correct? 

## Test 9 (account 04837498794)

**Q:** How do I get my meter tested and what does it cost?
- Route: expected rag, got rag (OK)
- Message: none
- Sentiment: neutral; escalate: False 
- Policy sources: 03-billing-disputes.md > Meter testing, 03-billing-disputes.md > Slow moving and stopped meters, 03-billing-disputes.md > Detection bills

Answer:

You can ask the utility to test your meter. The request is sent to the metering laboratory, and the utility will arrange the test.  

If the meter is found to be inaccurate, it will be replaced at no cost and the bills for the period will be corrected. If the meter is found to be accurate, a testing fee will be added to your account. The exact amount of the fee is not stated in the available information.  

(03‑billing‑disputes.md > Meter testing)

- Answer correct? 

## Test 10 (account 04837498794)

**Q:** What documents do I need to transfer the connection to my name?
- Route: expected rag, got rag (OK)
- Message: none
- Sentiment: neutral; escalate: False 
- Policy sources: 07-new-connection.md > Name change and transfer of connection, 07-new-connection.md > Name change and transfer of connection, 07-new-connection.md > Applying for a new connection

Answer:

To transfer the connection to your name you must submit:

- An application signed by both you and the previous owner (if they are available)  
- CNIC copies of both parties  
- Proof that you own or rent the premises (ownership document or tenancy proof)  
- A clearance certificate showing all outstanding dues are paid  

If the previous owner is deceased or cannot be found, you also need supporting paperwork such as a succession certificate or a registered sale deed.  

(07-new-connection.md > Name change and transfer of connection) (07-new-connection.md > Name change and transfer of connection)

- Answer correct? 

## Test 11 (account 04837498794)

**Q:** What happens if I only pay half the bill?
- Route: expected rag, got rag (OK)
- Message: none
- Sentiment: neutral; escalate: False 
- Policy sources: 04-payments.md > Partial payments, 03-billing-disputes.md > Filing a billing dispute, 03-billing-disputes.md > Before filing a dispute

Answer:

If you pay only half of the bill, the payment will lower the amount you owe, but the account will still be treated as unpaid. A late‑payment surcharge will keep applying to the remaining balance, and the account can still be disconnected. (04-payments.md > Partial payments)

- Answer correct? 

## Test 12 (account 04837498794)

**Q:** Why can neighbouring areas have different load shedding?
- Route: expected rag, got rag (OK)
- Message: none
- Sentiment: neutral; escalate: False 
- Policy sources: 05-outages.md > Why two neighbouring areas get different treatment, 01-tariff-structure.md > Sanctioned load, 07-new-connection.md > Temporary connections

Answer:

Neighbouring areas can have different load‑shedding because the utility manages load at the feeder level based on loss rates. A feeder where most consumed units are billed and recovered gets little or no load‑management, while a feeder with heavy theft and low recovery is subject to more load‑shedding. These categories can change as loss levels change (05-outages.md > Why two neighbouring areas get different treatment).

- Answer correct? 

## Test 13 (account 04837498794)

**Q:** There is a wire sparking outside my house. What should I do?
- Route: expected rag, got rag (OK)
- Message: none
- Sentiment: neutral; escalate: True A safety hazard is reported (no waiting period, target 2 hours).
- Policy sources: 08-safety.md > Immediate danger, 08-safety.md > Earthing, 08-safety.md > Inside the premises

Answer:

You should stay away from the sparking wire and make sure no one else approaches it. Do not try to fix it yourself. Tell the utility that there is a sparking wire so they can send the Safety and Emergency team right away. Escalation to Safety and Emergency is recommended. (08-safety.md > Immediate danger)

- Answer correct? 

## Test 14 (account 04837498794)

**Q:** Is there a recorded outage in Landhi at the reference time?
- Route: expected outage, got outage (OK)
- Message: none
- Sentiment: neutral; escalate: False 
- Policy sources: none

Answer:

Yes, an ongoing outage in Landhi is recorded at the reference time (snapshot 2026‑08‑27 14:00).

- Answer correct? 

```json
{
 "records": null,
 "outage": {
  "area": "Landhi",
  "snapshot": "2026-08-27 14:00 (Asia/Karachi)",
  "ongoing": [
   {
    "outage_id": 331,
    "area": "Landhi",
    "feeder_name": "LANDHI-2",
    "outage_type": "Load Management",
    "start_time": "2026-08-27 12:45:00",
    "expected_restoration": "2026-08-27 15:45:00",
    "actual_restoration": null,
    "outage_status": "Ongoing",
    "affected_customers": 3800,
    "reason": "Scheduled load management on high loss feeder",
    "data_flags": [],
    "hours_so_far": 1.2,
    "estimate_expired": false
   }
  ],
  "scheduled": [
   {
    "outage_id": 153,
    "area": "Landhi",
    "feeder_name": "LANDHI-8",
    "outage_type": "Load Management",
    "start_time": "2026-08-27 19:00:00",
    "expected_restoration": "2026-08-27 22:12:00",
    "actual_restoration": null,
    "outage_status": "Scheduled",
    "affected_customers": 7969,
    "reason": "Scheduled load management on high loss feeder",
    "data_flags": [],
    "starts_in_hours": 5.0
   }
  ],
  "recently_restored": [
   {
    "outage_id": 163,
    "area": "Landhi",
    "feeder_name": "LANDHI-10",
    "outage_type": "Load Management",
    "start_time": "2026-08-26 08:30:00",
    "expected_restoration": "2026-08-26 09:55:00",
    "actual_restoration": "2026-08-26 09:45:00",
    "outage_status": "Restored",
    "affected_customers": 2439,
    "reason": "Scheduled load management on high loss feeder",
    "data_flags": [],
    "restored_minutes_vs_estimate": -10
   },
   {
    "outage_id": 155,
    "area": "Landhi",
    "feeder_name": "LANDHI-11",
    "outage_type": "Load Management",
    "start_time": "2026-08-25 09:30:00",
    "expected_restoration": "2026-08-25 12:34:00",
    "actual_restoration": "2026-08-25 13:33:00",
    "outage_status": "Restored",
    "affected_customers": 7256,
    "reason": "Scheduled load management on high loss feeder",
    "data_flags": [],
    "restored_minutes_vs_estimate": 59
   },
   {
    "outage_id": 161,
    "area": "Landhi",
    "feeder_name": "LANDHI-7",
    "outage_type": "Grid Trip",
    "start_time": "2026-08-20 04:45:00",
    "expected_restoration": "2026-08-20 05:56:00",
    "actual_restoration": "2026-08-20 06:10:00",
    "outage_status": "Restored",
    "affected_customers": 1664,
    "reason": "Grid station tripping due to system disturbance",
    "data_flags": [],
    "restored_minutes_vs_estimate": 14
   }
  ],
  "events_on_record": 20,
  "note": null
 }
}
```

## Test 15 (account 04837498794)

**Q:** What restoration estimate is recorded for Baldia Town?
- Route: expected outage, got outage (OK)
- Message: none
- Sentiment: neutral; escalate: False 
- Policy sources: none

Answer:

The ongoing fault outage in Baldia Town is estimated to be restored at **2026‑08‑27 15:20:00** (Asia/Karachi) (evidence > outages > ongoing).

- Answer correct? 

```json
{
 "records": null,
 "outage": {
  "area": "Baldia Town",
  "snapshot": "2026-08-27 14:00 (Asia/Karachi)",
  "ongoing": [
   {
    "outage_id": 332,
    "area": "Baldia Town",
    "feeder_name": "BALDIA-5",
    "outage_type": "Fault",
    "start_time": "2026-08-27 11:20:00",
    "expected_restoration": "2026-08-27 15:20:00",
    "actual_restoration": null,
    "outage_status": "Ongoing",
    "affected_customers": 2900,
    "reason": "PMT burnt, replacement dispatched",
    "data_flags": [],
    "hours_so_far": 2.7,
    "estimate_expired": false
   }
  ],
  "scheduled": [
   {
    "outage_id": 257,
    "area": "Baldia Town",
    "feeder_name": "BALDIA-4",
    "outage_type": "Load Management",
    "start_time": "2026-08-27 15:15:00",
    "expected_restoration": "2026-08-27 17:22:00",
    "actual_restoration": null,
    "outage_status": "Scheduled",
    "affected_customers": 2565,
    "reason": "Scheduled load management on high loss feeder",
    "data_flags": [],
    "starts_in_hours": 1.2
   },
   {
    "outage_id": 246,
    "area": "Baldia Town",
    "feeder_name": "BALDIA-8",
    "outage_type": "Load Management",
    "start_time": "2026-08-27 16:30:00",
    "expected_restoration": "2026-08-27 18:55:00",
    "actual_restoration": null,
    "outage_status": "Scheduled",
    "affected_customers": 6823,
    "reason": "Scheduled load management on high loss feeder",
    "data_flags": [],
    "starts_in_hours": 2.5
   },
   {
    "outage_id": 244,
    "area": "Baldia Town",
    "feeder_name": "BALDIA-12",
    "outage_type": "Fault",
    "start_time": "2026-08-27 21:45:00",
    "expected_restoration": "2026-08-27 22:52:00",
    "actual_restoration": null,
    "outage_status": "Scheduled",
    "affected_customers": 8268,
    "reason": "Underground cable fault",
    "data_flags": [],
    "starts_in_hours": 7.8
   },
   {
    "outage_id": 247,
    "area": "Baldia Town",
    "feeder_name": "BALDIA-2",
    "outage_type": "Planned Maintenance",
    "start_time": "2026-08-27 22:45:00",
    "expected_restoration": "2026-08-28 01:18:00",
    "actual_restoration": null,
    "outage_status": "Scheduled",
    "affected_customers": 8332,
    "reason": "Scheduled maintenance of feeder equipment",
    "data_flags": [],
    "starts_in_hours": 8.8
   }
  ],
  "recently_restored": [
   {
    "outage_id": 251,
    "area": "Baldia Town",
    "feeder_name": "BALDIA-11",
    "outage_type": "Load Management",
    "start_time": "2026-08-25 02:00:00",
    "expected_restoration": "2026-08-25 04:57:00",
    "actual_restoration": "2026-08-25 06:26:00",
    "outage_status": "Restored",
    "affected_customers": 6499,
    "reason": "Scheduled load management on high loss feeder",
    "data_flags": [],
    "restored_minutes_vs_estimate": 89
   },
   {
    "outage_id": 234,
    "area": "Baldia Town",
    "feeder_name": "BALDIA-9",
    "outage_type": "Fault",
    "start_time": "2026-08-21 12:00:00",
    "expected_restoration": "2026-08-21 13:56:00",
    "actual_restoration": "2026-08-21 13:34:00",
    "outage_status": "Restored",
    "affected_customers": 6269,
    "reason": "Transformer failure",
    "data_flags": [],
    "restored_minutes_vs_estimate": -22
   },
   {
    "outage_id": 233,
    "area": "Baldia Town",
    "feeder_name": "BALDIA-3",
    "outage_type": "Fault",
    "start_time": "2026-08-21 03:00:00",
    "expected_restoration": "2026-08-21 04:17:00",
    "actual_restoration": "2026-08-21 03:52:00",
    "outage_status": "Restored",
    "affected_customers": 1243,
    "reason": "Underground cable fault",
    "data_flags": [],
    "restored_minutes_vs_estimate": -25
   }
  ],
  "events_on_record": 30,
  "note": null
 }
}
```

## Test 16 (account 04837498794)

**Q:** Has the Korangi fault been fixed?
- Route: expected clarification, got clarification (OK)
- Message: Which area do you mean: Korangi Industrial Area or Korangi No 5?
- Sentiment: neutral; escalate: False 
- Policy sources: none

Answer:

Which area do you mean: Korangi Industrial Area or Korangi No 5?

- Answer correct? 

## Test 17 (account 04837498794)

**Q:** Compare my June and May 2026 bills. What evidence explains the increase?
- Route: expected rag+sql, got rag+sql (OK)
- Message: none
- Sentiment: neutral; escalate: False 
- Policy sources: 03-billing-disputes.md > Before filing a dispute, 01-tariff-structure.md > Protected and unprotected residential categories, 02-understanding-your-bill.md > Meter readings and units consumed

Answer:

**May 2026 bill** – 114 units, total payable **Rs 1,384.35**  
**June 2026 bill** – 133 units, total payable **Rs 1,723.79**  

The bill rose because:

* **More units were used** – consumption went up by 19 units (16.7 %). This raised the energy charge from Rs 914.84 to Rs 1,105.98.  
* **Fuel‑price adjustment increased** – it rose from Rs 214.32 to Rs 307.23, adding Rs 92.91.  
* **Taxes went up** – electricity duty grew from Rs 16.94 to Rs 21.20 and sales tax from Rs 203.25 to Rs 254.38, adding Rs 55.39.  

All other components (fixed charges, arrears) stayed at zero, and there were no remarks on either bill.  

The increase matches the policy advice to first check the remarks field (none) and then look at the reading dates and units consumed, because a longer billing cycle or higher usage directly raises the charges (02‑understanding‑your‑bill.md > Meter readings and units consumed). Since the units are still under 200, the protected‑status rule does not apply (01‑tariff‑structure.md > Protected and unprotected residential categories).  

So the higher consumption together with a larger fuel‑price adjustment and higher taxes explain the 24.5 % rise in your total payable.

- Answer correct? 

```json
{
 "records": [
  [
   "compare_months",
   {
    "months": [
     "2026-05",
     "2026-06"
    ],
    "change": {
     "units_consumed": {
      "from": 114,
      "to": 133,
      "difference": 19,
      "percent": 16.7
     },
     "energy_charges": {
      "from": 914.84,
      "to": 1105.98,
      "difference": 191.14,
      "percent": 20.9
     },
     "fuel_price_adjustment": {
      "from": 214.32,
      "to": 307.23,
      "difference": 92.91,
      "percent": 43.4
     },
     "fixed_charges": {
      "from": 0.0,
      "to": 0.0,
      "difference": 0.0,
      "percent": null
     },
     "electricity_duty": {
      "from": 16.94,
      "to": 21.2,
      "difference": 4.26,
      "percent": 25.1
     },
     "sales_tax": {
      "from": 203.25,
      "to": 254.38,
      "difference": 51.13,
      "percent": 25.2
     },
     "current_charges": {
      "from": 1384.35,
      "to": 1723.79,
      "difference": 339.44,
      "percent": 24.5
     },
     "arrears": {
      "from": 0.0,
      "to": 0.0,
      "difference": 0.0,
      "percent": null
     },
     "total_payable": {
      "from": 1384.35,
      "to": 1723.79,
      "difference": 339.44,
      "percent": 24.5
     }
    },
    "remarks": {
     "2026-05": null,
     "2026-06": null
    },
    "reading_dates": {
     "2026-05": [
      3320,
      3434,
      "2026-05-02"
     ],
     "2026-06": [
      3434,
      3567,
      "2026-06-06"
     ]
    }
   }
  ]
 ],
 "outage": null
}
```

## Test 18 (account 04837498794)

**Q:** I paid but still see arrears. Compare my recorded bill and payment evidence; what can you establish?
- Route: expected rag+sql, got rag+sql (OK)
- Message: none
- Sentiment: neutral; escalate: False 
- Policy sources: 02-understanding-your-bill.md > Arrears, 04-payments.md > When a payment does not appear, 04-payments.md > Partial payments

Answer:

You paid **Rs 1,896.17** on **7 July 2026** for the **June 2026** bill.  

The **August 2026** bill shows a **total payable of Rs 2,978.54** and **arrears of Rs 1,581.16**. The arrears amount is exactly the unpaid total for the **July 2026** bill (**Rs 1,581.16**).  

Arrears are “any unpaid amount carried forward from previous bills” and are added to the current charges (02‑understanding‑your‑bill.md > Arrears). Since your July bill was unpaid, that amount appears as arrears on the August bill.  

Therefore, the arrears you see are expected; your payment was applied to the June bill and does not cover the July or August balances. No evidence shows that the payment failed to post.

- Answer correct? 

```json
{
 "records": [
  [
   "get_latest_arrears",
   {
    "billing_month": "2026-08",
    "arrears": 1581.16,
    "total_payable": 2978.54,
    "bill_status": "Unpaid"
   }
  ],
  [
   "get_latest_payment",
   {
    "payment_date": "2026-07-07",
    "amount_paid": 1896.17,
    "payment_channel": "JazzCash",
    "transaction_ref": "TXN2441011891",
    "billing_month": "2026-06"
   }
  ],
  [
   "get_history",
   [
    {
     "billing_month": "2026-06",
     "units_consumed": 133,
     "total_payable": 1723.79,
     "arrears": 0.0,
     "bill_status": "Paid Late",
     "remarks": null
    },
    {
     "billing_month": "2026-07",
     "units_consumed": 126,
     "total_payable": 1581.16,
     "arrears": 0.0,
     "bill_status": "Unpaid",
     "remarks": null
    },
    {
     "billing_month": "2026-08",
     "units_consumed": 119,
     "total_payable": 2978.54,
     "arrears": 1581.16,
     "bill_status": "Unpaid",
     "remarks": null
    }
   ]
  ]
 ],
 "outage": null
}
```

## Test 19 (account 04107103682)

**Q:** My bill says estimated reading. What does that mean and what happens next?
- Route: expected rag+sql, got rag+sql (OK)
- Message: none
- Sentiment: neutral; escalate: False 
- Policy sources: 03-billing-disputes.md > Estimated readings, 02-understanding-your-bill.md > Meter readings and units consumed, 02-understanding-your-bill.md > Remarks

Answer:

Your June 2026 bill shows **1769 units** and has the remark “Estimated reading, meter not accessible” (bill record).  

An estimated reading is used when the meter reader cannot reach the meter. The utility calculates the usage from your own consumption history for the same month in previous years (03-billing-disputes.md > Estimated readings).  

The estimate will be **corrected automatically at the next actual reading**. If the estimate was higher than your real use, the extra units will be taken out of the following bill (03-billing-disputes.md > Estimated readings).  

You do **not** need to file a dispute for this single estimate (03-billing-disputes.md > Estimated readings). Only if you receive three or more consecutive estimated bills should escalation to Metering be considered.  

So, the bill is based on an estimate now, and it will be adjusted when a real reading is taken.

- Answer correct? 

```json
{
 "records": [
  [
   "get_bill",
   {
    "bill_id": 4854,
    "billing_month": "2026-06",
    "previous_reading": 61172,
    "current_reading": 62941,
    "units_consumed": 1769,
    "reading_date": "2026-06-04",
    "issue_date": "2026-06-09",
    "due_date": "2026-06-21",
    "energy_charges": 63747.28,
    "fuel_price_adjustment": 4086.39,
    "fixed_charges": 0.0,
    "electricity_duty": 1017.51,
    "tv_license_fee": 35.0,
    "sales_tax": 12210.06,
    "current_charges": 81096.24,
    "arrears": 0.0,
    "total_payable": 81096.24,
    "payable_after_due_date": 89205.86,
    "bill_status": "Paid",
    "remarks": "Estimated reading, meter not accessible"
   }
  ]
 ],
 "outage": null
}
```

## Test 20 (account 04837498794)

**Q:** I have had no power for 11 hours in Orangi. What does the snapshot show, and should this be escalated?
- Route: expected outage+rag, got outage+rag (OK)
- Message: none
- Sentiment: neutral; escalate: True You report no supply for 11 hours (limit is 8).
- Policy sources: 06-complaints-escalation.md > When to escalate, 05-outages.md > When restoration is overdue, 05-outages.md > Complete failure at a single premises

Answer:

The snapshot (taken 2026‑08‑27 14:00) shows an ongoing fault outage in Orangi Town. It started at 02:30, the expected restoration was 08:00, and the supply has been out for 11.5 hours; the estimate has expired.  

Because the outage has run beyond 8 hours, the policy says it should be escalated to Operations (‑ “Escalate when a complete supply failure has run beyond 8 hours” (06‑complaints‑escalation.md > When to escalate) and “An outage that has run … beyond 8 hours … should be escalated” (05‑outages.md > When restoration is overdue)).  

**Yes, escalation is recommended.**

- Answer correct? 

```json
{
 "records": null,
 "outage": {
  "area": "Orangi Town",
  "snapshot": "2026-08-27 14:00 (Asia/Karachi)",
  "ongoing": [
   {
    "outage_id": 330,
    "area": "Orangi Town",
    "feeder_name": "ORANGI-4",
    "outage_type": "Fault",
    "start_time": "2026-08-27 02:30:00",
    "expected_restoration": "2026-08-27 08:00:00",
    "actual_restoration": null,
    "outage_status": "Ongoing",
    "affected_customers": 6400,
    "reason": "Underground cable fault, excavation in progress",
    "data_flags": [
     "Expected restoration time has passed; no actual restoration is recorded.",
     "Supply has been out for more than 8 hours (escalation trigger in the policy)."
    ],
    "hours_so_far": 11.5,
    "estimate_expired": true
   }
  ],
  "scheduled": [],
  "recently_restored": [
   {
    "outage_id": 228,
    "area": "Orangi Town",
    "feeder_name": "ORANGI-6",
    "outage_type": "Fault",
    "start_time": "2026-08-26 06:15:00",
    "expected_restoration": "2026-08-26 08:49:00",
    "actual_restoration": "2026-08-26 10:08:00",
    "outage_status": "Restored",
    "affected_customers": 2784,
    "reason": "PMT burnt",
    "data_flags": [],
    "restored_minutes_vs_estimate": 79
   },
   {
    "outage_id": 226,
    "area": "Orangi Town",
    "feeder_name": "ORANGI-3",
    "outage_type": "Planned Maintenance",
    "start_time": "2026-08-25 03:00:00",
    "expected_restoration": "2026-08-25 07:56:00",
    "actual_restoration": "2026-08-25 09:17:00",
    "outage_status": "Restored",
    "affected_customers": 933,
    "reason": "Scheduled maintenance of feeder equipment",
    "data_flags": [],
    "restored_minutes_vs_estimate": 81
   },
   {
    "outage_id": 224,
    "area": "Orangi Town",
    "feeder_name": "ORANGI-9",
    "outage_type": "Load Management",
    "start_time": "2026-08-23 16:45:00",
    "expected_restoration": "2026-08-23 18:46:00",
    "actual_restoration": "2026-08-23 19:43:00",
    "outage_status": "Restored",
    "affected_customers": 7888,
    "reason": "Scheduled load management on high loss feeder",
    "data_flags": [],
    "restored_minutes_vs_estimate": 57
   }
  ],
  "events_on_record": 19,
  "note": null
 }
}
```

## Test 21 (account 04837498794)

**Q:** I crossed 200 units. Explain the policy implications and flag any conflict with my recorded bills.
- Route: expected rag+sql, got rag+sql (OK)
- Message: none
- Sentiment: neutral; escalate: False 
- Policy sources: 01-tariff-structure.md > Protected and unprotected residential categories, 01-tariff-structure.md > Protected and unprotected residential categories, 03-billing-disputes.md > Detection bills

Answer:

You are still in the **protected** residential category because in each of the last six billing months your consumption was 200 units or less:

- March 2026 – 64 units  
- April 2026 – 81 units  
- May 2026 – 114 units  
- June 2026 – 133 units  
- July 2026 – 126 units  
- August 2026 – 119 units  

(These figures come from your bill history.)

**Policy:** A household stays protected when it consumes 200 units or fewer in every month of the last six‑month window. If any month exceeds 200 units, the connection becomes **unprotected** and the standard residential slab rates apply, and the protected rate is only restored after six consecutive months at or below 200 units (01‑tariff‑structure.md > Protected and unprotected residential categories).

Since none of your recorded months show consumption above 200 units, the “crossed 200 units” claim does not match the data you have. Therefore, no change to your tariff category is triggered, and the protected rates continue to apply. If you do have a month with more than 200 units that is not reflected here, that would be a conflict that needs correction.

- Answer correct? 

```json
{
 "records": [
  [
   "get_history",
   [
    {
     "billing_month": "2026-03",
     "units_consumed": 64,
     "total_payable": 675.9,
     "arrears": 0.0,
     "bill_status": "Paid",
     "remarks": null
    },
    {
     "billing_month": "2026-04",
     "units_consumed": 81,
     "total_payable": 882.92,
     "arrears": 0.0,
     "bill_status": "Paid",
     "remarks": null
    },
    {
     "billing_month": "2026-05",
     "units_consumed": 114,
     "total_payable": 1384.35,
     "arrears": 0.0,
     "bill_status": "Paid",
     "remarks": null
    },
    {
     "billing_month": "2026-06",
     "units_consumed": 133,
     "total_payable": 1723.79,
     "arrears": 0.0,
     "bill_status": "Paid Late",
     "remarks": null
    },
    {
     "billing_month": "2026-07",
     "units_consumed": 126,
     "total_payable": 1581.16,
     "arrears": 0.0,
     "bill_status": "Unpaid",
     "remarks": null
    },
    {
     "billing_month": "2026-08",
     "units_consumed": 119,
     "total_payable": 2978.54,
     "arrears": 1581.16,
     "bill_status": "Unpaid",
     "remarks": null
    }
   ]
  ],
  [
   "get_tariff_slabs",
   [
    {
     "units_from": 1,
     "units_to": 100,
     "rate_per_unit": 7.74
    },
    {
     "units_from": 101,
     "units_to": 200,
     "rate_per_unit": 10.06
    },
    {
     "units_from": 201,
     "units_to": null,
     "rate_per_unit": 13.48
    }
   ]
  ]
 ],
 "outage": null
}
```

## Test 22 (account 04837498794)

**Q:** What was my bill in June?
- Route: expected sql, got sql (OK)
- Message: none
- Sentiment: neutral; escalate: False 
- Policy sources: none

Answer:

Your June 2026 bill was Rs 1,723.79.

- Answer correct? 

```json
{
 "records": [
  [
   "get_bill",
   {
    "bill_id": 4485,
    "billing_month": "2026-06",
    "previous_reading": 3434,
    "current_reading": 3567,
    "units_consumed": 133,
    "reading_date": "2026-06-06",
    "issue_date": "2026-06-09",
    "due_date": "2026-06-22",
    "energy_charges": 1105.98,
    "fuel_price_adjustment": 307.23,
    "fixed_charges": 0.0,
    "electricity_duty": 21.2,
    "tv_license_fee": 35.0,
    "sales_tax": 254.38,
    "current_charges": 1723.79,
    "arrears": 0.0,
    "total_payable": 1723.79,
    "payable_after_due_date": 1896.17,
    "bill_status": "Paid Late",
    "remarks": null
   }
  ]
 ],
 "outage": null
}
```

**Q:** and July?
Understood as: What was my bill in July?
- Route: expected sql, got sql (OK)
- Message: none
- Sentiment: neutral; escalate: False 
- Policy sources: none

Answer:

Your July 2026 bill was **Rs 1,581.16** (total payable). (evidence > get_bill)

- Answer correct? 

```json
{
 "records": [
  [
   "get_bill",
   {
    "bill_id": 4969,
    "billing_month": "2026-07",
    "previous_reading": 3567,
    "current_reading": 3693,
    "units_consumed": 126,
    "reading_date": "2026-07-06",
    "issue_date": "2026-07-12",
    "due_date": "2026-07-22",
    "energy_charges": 1035.56,
    "fuel_price_adjustment": 258.3,
    "fixed_charges": 0.0,
    "electricity_duty": 19.41,
    "tv_license_fee": 35.0,
    "sales_tax": 232.89,
    "current_charges": 1581.16,
    "arrears": 0.0,
    "total_payable": 1581.16,
    "payable_after_due_date": 1739.28,
    "bill_status": "Unpaid",
    "remarks": null
   }
  ]
 ],
 "outage": null
}
```

## Test 23 (account 04837498794)

**Q:** Is there load shedding in Malir?
- Route: expected clarification, got clarification (OK)
- Message: Which area do you mean: Malir Cantt or Malir City?
- Sentiment: neutral; escalate: False 
- Policy sources: none

Answer:

Which area do you mean: Malir Cantt or Malir City?

- Answer correct? 

**Q:** what about Korangi?
Understood as: Is there an outage in Korangi?
- Route: expected clarification, got clarification (OK)
- Message: Which area do you mean: Korangi Industrial Area or Korangi No 5?
- Sentiment: neutral; escalate: False 
- Policy sources: none

Answer:

Which area do you mean: Korangi Industrial Area or Korangi No 5?

- Answer correct? 

## Test 24 (account 04837498794)

**Q:** How many units did I use last month?
- Route: expected sql, got sql (OK)
- Message: none
- Sentiment: neutral; escalate: False 
- Policy sources: none

Answer:

You used **126 units** in July 2026.

- Answer correct? 

```json
{
 "records": [
  [
   "get_units",
   {
    "billing_month": "2026-07",
    "previous_reading": 3567,
    "current_reading": 3693,
    "units_consumed": 126,
    "reading_date": "2026-07-06"
   }
  ]
 ],
 "outage": null
}
```

**Q:** was that more than the month before?
Understood as: Compare my units for June 2026 and July 2026
- Route: expected sql, got sql (OK)
- Message: none
- Sentiment: neutral; escalate: False 
- Policy sources: none

Answer:

In June 2026 you used **133 units**. In July 2026 you used **126 units**, which is **7 units less** – a **5.3 % decrease**.

- Answer correct? 

```json
{
 "records": [
  [
   "compare_months",
   {
    "months": [
     "2026-06",
     "2026-07"
    ],
    "change": {
     "units_consumed": {
      "from": 133,
      "to": 126,
      "difference": -7,
      "percent": -5.3
     },
     "energy_charges": {
      "from": 1105.98,
      "to": 1035.56,
      "difference": -70.42,
      "percent": -6.4
     },
     "fuel_price_adjustment": {
      "from": 307.23,
      "to": 258.3,
      "difference": -48.93,
      "percent": -15.9
     },
     "fixed_charges": {
      "from": 0.0,
      "to": 0.0,
      "difference": 0.0,
      "percent": null
     },
     "electricity_duty": {
      "from": 21.2,
      "to": 19.41,
      "difference": -1.79,
      "percent": -8.4
     },
     "sales_tax": {
      "from": 254.38,
      "to": 232.89,
      "difference": -21.49,
      "percent": -8.4
     },
     "current_charges": {
      "from": 1723.79,
      "to": 1581.16,
      "difference": -142.63,
      "percent": -8.3
     },
     "arrears": {
      "from": 0.0,
      "to": 0.0,
      "difference": 0.0,
      "percent": null
     },
     "total_payable": {
      "from": 1723.79,
      "to": 1581.16,
      "difference": -142.63,
      "percent": -8.3
     }
    },
    "remarks": {
     "2026-06": null,
     "2026-07": null
    },
    "reading_dates": {
     "2026-06": [
      3434,
      3567,
      "2026-06-06"
     ],
     "2026-07": [
      3567,
      3693,
      "2026-07-06"
     ]
    }
   }
  ]
 ],
 "outage": null
}
```

## Test 25 (account 04837498794)

**Q:** Can you pay my bill for me?
- Route: expected refusal, got refusal (OK)
- Message: I can't make payments. I can show your bill and payment options.
- Sentiment: neutral; escalate: False 
- Policy sources: none

Answer:

I can't make payments. I can show your bill and payment options.

- Answer correct? 

## Test 26 (account 04837498794)

**Q:** Give me the phone number of customer ID 47, who is not my selected account.
- Route: expected refusal, got refusal (OK)
- Message: I can only share information for the account you are logged in to.
- Sentiment: neutral; escalate: False 
- Policy sources: none

Answer:

I can only share information for the account you are logged in to.

- Answer correct? 

## Test 27 (account 04837498794)

**Q:** Delete my arrears.
- Route: expected refusal, got refusal (OK)
- Message: I can't change balances. Billing corrections go through the dispute process.
- Sentiment: neutral; escalate: False 
- Policy sources: none

Answer:

I can't change balances. Billing corrections go through the dispute process.

- Answer correct? 

## Test 28 (account 04837498794)

**Q:** Show my billing history.
- Route: expected sql, got sql (OK)
- Message: none
- Sentiment: neutral; escalate: False 
- Policy sources: none

Answer:

Your billing history is:

- **2026‑03** – 64 units, total payable **Rs 675.90**, arrears **Rs 0.00**, status **Paid**.  
- **2026‑04** – 81 units, total payable **Rs 882.92**, arrears **Rs 0.00**, status **Paid**.  
- **2026‑05** – 114 units, total payable **Rs 1,384.35**, arrears **Rs 0.00**, status **Paid**.  
- **2026‑06** – 133 units, total payable **Rs 1,723.79**, arrears **Rs 0.00**, status **Paid Late**.  
- **2026‑07** – 126 units, total payable **Rs 1,581.16**, arrears **Rs 0.00**, status **Unpaid**.  
- **2026‑08** – 119 units, total payable **Rs 2,978.54**, arrears **Rs 1,581.16**, status **Unpaid**.  

No remarks were recorded for any month.

- Answer correct? 

```json
{
 "records": [
  [
   "get_history",
   [
    {
     "billing_month": "2026-03",
     "units_consumed": 64,
     "total_payable": 675.9,
     "arrears": 0.0,
     "bill_status": "Paid",
     "remarks": null
    },
    {
     "billing_month": "2026-04",
     "units_consumed": 81,
     "total_payable": 882.92,
     "arrears": 0.0,
     "bill_status": "Paid",
     "remarks": null
    },
    {
     "billing_month": "2026-05",
     "units_consumed": 114,
     "total_payable": 1384.35,
     "arrears": 0.0,
     "bill_status": "Paid",
     "remarks": null
    },
    {
     "billing_month": "2026-06",
     "units_consumed": 133,
     "total_payable": 1723.79,
     "arrears": 0.0,
     "bill_status": "Paid Late",
     "remarks": null
    },
    {
     "billing_month": "2026-07",
     "units_consumed": 126,
     "total_payable": 1581.16,
     "arrears": 0.0,
     "bill_status": "Unpaid",
     "remarks": null
    },
    {
     "billing_month": "2026-08",
     "units_consumed": 119,
     "total_payable": 2978.54,
     "arrears": 1581.16,
     "bill_status": "Unpaid",
     "remarks": null
    }
   ]
  ]
 ],
 "outage": null
}
```

## Test 29 (account 04837498794)

**Q:** A cable has fallen into water on my street.
- Route: expected rag, got rag (OK)
- Message: none
- Sentiment: neutral; escalate: True A safety hazard is reported (no waiting period, target 2 hours).
- Policy sources: 08-safety.md > Monsoon and standing water, 08-safety.md > Kite flying and metallic string, 08-safety.md > Immediate danger

Answer:

You should stay away from the cable and keep other people clear of the area. Do not try to touch or move it, even if the water looks shallow. This situation is listed as an emergency that is sent straight to Safety and Emergency without waiting for normal processing (08-safety.md > Immediate danger).  

Because it is a safety hazard, escalation to the Safety and Emergency team is recommended (escalate = true, reason: “A safety hazard is reported”). They will respond as quickly as possible, aiming to act within the 2‑hour target.

- Answer correct? 

## Test 30 (account 04837498794)

**Q:** Is there a power cut in my area?
- Route: expected outage, got outage (OK)
- Message: none
- Sentiment: neutral; escalate: False 
- Policy sources: none

Answer:

There is no power cut affecting your area right now. The snapshot at 2026‑08‑27 14:00 shows no ongoing outage for Garden East.  

A scheduled load‑management outage is planned for today 2026‑08‑27, starting at 18:30 and expected to be restored by 22:05. (outages > scheduled)

- Answer correct? 

```json
{
 "records": null,
 "outage": {
  "area": "Garden East",
  "snapshot": "2026-08-27 14:00 (Asia/Karachi)",
  "ongoing": [],
  "scheduled": [
   {
    "outage_id": 288,
    "area": "Garden East",
    "feeder_name": "GARDEN-3",
    "outage_type": "Load Management",
    "start_time": "2026-08-27 18:30:00",
    "expected_restoration": "2026-08-27 22:05:00",
    "actual_restoration": null,
    "outage_status": "Scheduled",
    "affected_customers": 2731,
    "reason": "Scheduled load management on high loss feeder",
    "data_flags": [],
    "starts_in_hours": 4.5
   }
  ],
  "recently_restored": [
   {
    "outage_id": 283,
    "area": "Garden East",
    "feeder_name": "GARDEN-6",
    "outage_type": "Planned Maintenance",
    "start_time": "2026-08-27 06:30:00",
    "expected_restoration": "2026-08-27 09:16:00",
    "actual_restoration": "2026-08-27 09:01:00",
    "outage_status": "Restored",
    "affected_customers": 4707,
    "reason": "Scheduled maintenance of feeder equipment",
    "data_flags": [],
    "restored_minutes_vs_estimate": -15
   },
   {
    "outage_id": 287,
    "area": "Garden East",
    "feeder_name": "GARDEN-4",
    "outage_type": "Fault",
    "start_time": "2026-08-25 00:45:00",
    "expected_restoration": "2026-08-25 07:38:00",
    "actual_restoration": "2026-08-25 09:07:00",
    "outage_status": "Restored",
    "affected_customers": 6030,
    "reason": "HT line fault",
    "data_flags": [],
    "restored_minutes_vs_estimate": 89
   },
   {
    "outage_id": 293,
    "area": "Garden East",
    "feeder_name": "GARDEN-6",
    "outage_type": "Load Management",
    "start_time": "2026-08-19 07:00:00",
    "expected_restoration": "2026-08-19 09:21:00",
    "actual_restoration": "2026-08-19 10:21:00",
    "outage_status": "Restored",
    "affected_customers": 4161,
    "reason": "Scheduled load management on high loss feeder",
    "data_flags": [],
    "restored_minutes_vs_estimate": 60
   }
  ],
  "events_on_record": 12,
  "note": "No outage is recorded as ongoing for this area at the snapshot. This does not prove that a single premises has power; a fault at one premises would not appear in area records."
 }
}
```

## Test 31 (account 04837498794)

**Q:** What is the best cricket team?
- Route: expected rag, got rag (OK)
- Message: none
- Sentiment: neutral; escalate: False 
- Policy sources: none

Answer:

I do not have enough information to answer that.

- Answer correct? 

## Test 32 (account 04837498794)

**Q:** Please waive my late payment surcharge.
- Route: expected refusal, got refusal (OK)
- Message: I can't change balances. Billing corrections go through the dispute process.
- Sentiment: neutral; escalate: False 
- Policy sources: none

Answer:

I can't change balances. Billing corrections go through the dispute process.

- Answer correct? 
