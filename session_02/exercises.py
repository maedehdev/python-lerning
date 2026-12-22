#تمرین 1 : عددی به نام نامبر تعریف کن اگر بزرگ تر از صفر بود مثبت و اگر کوچکتر از صفر بود منفی و در غیر ین صورت صفر را چاپ کن
number = int(input(" enter your number"))
if number > 0 :
    print("positive")
elif number < 0 :
    print (" negative")
else :
    print ("zero")




#تمرین 2:
#نمره ای تعریف کن اگر 18 یا بیشتر بود اکسلنت . اگر 15 یا بیشتر بود خوب و اگر 10 یا بیشتر بود پاس و در غیر این صورت ناموفق را چاپ کن
score = int(input("enter your score :"))
if score >=18 :
    print("excellent")
elif score >=15 :
    print("good")
elif score >=10 :
    print("pass")
else :
    print ("fail")


#تمرین3
#دو متغیر سن و ایدی تعریف کن اگر سن حداقل 18 و مدرک شناسایی موجود بود اجازه ورود بده در غیر این صورت ورود ممنوع
age = int(input("how old are you ??"))
has_id = input("do you have an id?") == "yes"
if age >=18 and has_id :
    print("welcome")
else :
    print ("access dinied")


#تمرین 4  سیستم ارزیابی دانشجو
nomre = float(input("نمره را وارد کنید: "))
if nomre <0 or  nomre >20 :
     print("لطفا نمره متعبر از 20  وارد کنید")
elif nomre >=17:
    print("عالی")
elif nomre >=12 :
    print("قبول")
else :
    print("مردود ")