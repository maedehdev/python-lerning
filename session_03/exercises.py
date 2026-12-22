#تمرین1
#اگر خرید بیشتر یا مساوی یک میلیون باشد یا مشتری عضویت داشته باشد تخفیف میگیرد 
payment = float(input("enter payment"))
membership = input("do you have membership?") == "yes"
if payment>=1000000 or membership :
    print("you are eligibale for a discont")
else:
    print("you are not eligibale for a discont")

#تمرین2
#یک سیستم ورود به ساختمان طراحی کن 
#سن حداقل 18 سال و شحص باید کارت ورود یامهمان ویژه باشد
#شخص نباید مسدود شده باشد
age = int(input("how old are you?"))
has_card= input("do you have card?") == "yes"
is_vip =input ("you are vip guest?") =="yes"
is_banned = input("you are banned?")== "yes"
if age>=18 and (has_card or is_vip) and not is_banned :
    print("allowed entry")
else:
    print("not allowed entry")