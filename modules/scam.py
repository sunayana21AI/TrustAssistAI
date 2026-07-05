keywords=[
"otp",
"bank account",
"kyc",
"credit card",
"urgent payment",
"password",
"upi",
"transaction",
"verify account"
]


def detect_scam(text):

    text=text.lower()

    found=[]

    for word in keywords:
        if word in text:
            found.append(word)


    score=len(found)*15


    if score>100:
        score=95


    if score==0:
        status="Safe"
    else:
        status="Possible Scam"


    return status,score,found