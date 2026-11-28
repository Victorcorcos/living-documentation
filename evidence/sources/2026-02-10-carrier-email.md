From: Pat Morgan (Carrier support)
To: Acme shipping team
Date: 2026-02-10
Subject: Re: Parcel API questions

Hi team,

Answers below.

1. Idempotency: send a unique value per shipment in `Idempotency-Key`. Repeating it within
   30 days returns the existing shipment with 200 instead of creating a new one. The sandbox
   and production behave the same way.

2. Cancellation: a shipment can be cancelled until pickup. After pickup, cancel returns 409
   and you need the return flow instead.

Best,
Pat
