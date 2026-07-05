import random
import pandas as pd

safe_messages = []

otp_templates = [
    "Your OTP for login is {otp}. Do not share this OTP with anyone.",
    "OTP {otp} is required to complete your transaction. Never share it.",
    "Your verification code is {otp}. Valid for 5 minutes.",
    "Your SBI Internet Banking OTP is {otp}. Do not disclose it to anyone.",
    "OTP {otp} is required for password reset. Ignore if not requested."
]

bank_templates = [
    "Rs. {amt} has been credited to your SBI account. Available balance updated.",
    "Debit Alert: Rs. {amt} spent using your Debit Card.",
    "NEFT transaction of Rs. {amt} completed successfully.",
    "Interest of Rs. {amt} credited to your savings account.",
    "Your account statement for this month is available in the official banking app."
]

delivery_templates = [
    "Your Amazon package has been shipped. Tracking ID: {id}.",
    "Shadowfax: Your parcel is out for delivery today. Tracking ID: {id}.",
    "Ekart Logistics: Your Flipkart order will arrive today.",
    "Blue Dart: Shipment will be delivered tomorrow.",
    "Delhivery: Package picked up successfully.",
    "DTDC: Shipment reached your nearest hub.",
    "India Post: Parcel dispatched successfully."
]

shopping_templates = [
    "Thank you for shopping with Amazon. Your order has been confirmed.",
    "Flipkart: Your order has been packed successfully.",
    "Myntra: Your order has been shipped.",
    "Ajio: Return request approved.",
    "Meesho: Order delivered successfully."
]

upi_templates = [
    "You paid ₹{amt} using Google Pay.",
    "PhonePe: Payment of ₹{amt} completed successfully.",
    "Paytm: Money received successfully.",
    "UPI transaction of ₹{amt} completed.",
    "Refund of ₹{amt} processed successfully."
]

office_templates = [
    "Your interview is scheduled tomorrow at 10 AM.",
    "Meeting starts at 2 PM today.",
    "HR has shortlisted your profile.",
    "Assignment submission deadline is Friday.",
    "Semester examinations begin next week."
]

health_templates = [
    "Your appointment is confirmed for tomorrow.",
    "Apollo Hospital: Your lab reports are available.",
    "Medicine order delivered successfully.",
    "Vaccination reminder for tomorrow.",
    "Health check-up scheduled this Friday."
]

travel_templates = [
    "IRCTC ticket confirmed successfully.",
    "Your flight has been rescheduled.",
    "Boarding starts at Gate 12.",
    "Your cab has arrived.",
    "Train will depart on time."
]

telecom_templates = [
    "Your Jio recharge is successful.",
    "Airtel data pack activated.",
    "VI bill payment received.",
    "Unlimited data activated successfully.",
    "SIM verification completed."
]

gov_templates = [
    "Passport application updated successfully.",
    "Income Tax return filed successfully.",
    "DigiLocker document available.",
    "Driving licence renewed successfully.",
    "Aadhaar update request received."
]


def otp():
    return str(random.randint(100000,999999))


def amount():
    return random.choice([199,299,499,599,999,1250,2500,5000,12000])


def tracking():
    letters="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    return "".join(random.choice(letters) for _ in range(2))+str(random.randint(100000000,999999999))


groups = [
    otp_templates,
    bank_templates,
    delivery_templates,
    shopping_templates,
    upi_templates,
    office_templates,
    health_templates,
    travel_templates,
    telecom_templates,
    gov_templates
]


for group in groups:

    for i in range(25):

        msg=random.choice(group)

        msg=msg.format(
            otp=otp(),
            amt=amount(),
            id=tracking()
        )

        safe_messages.append({
            "text":msg,
            "label":0
        })


df=pd.DataFrame(safe_messages)

print(df.head())

print()

print("Total Safe Messages :",len(df))

df.to_csv("generated_safe_messages.csv",index=False)

print("Dataset Saved Successfully")