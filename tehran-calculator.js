/* Ditoman — Tehran independent-living calculator (article independent-living-tehran-30m-salary, fa + en).
   Everything runs in the reader's browser: no amount is stored, sent, put in a URL or in an analytics event.
   Money unit everywhere: million tomans. Listing rows: Ditoman's sample of 23–29 December 2026 (2–8 Dey 1405). */
(function (root) {
  "use strict";
  var ROWS = [{"id":1,"n":"شادآباد","a":58,"d":850,"r":0,"t":8,"s":"دیوار","u":"https://divar.ir/v/-/wazoL690","note":"رهن کامل، بدون اجاره ماهانه طبق فرم","age":10,"checked":true},{"id":2,"n":"شادآباد","a":58,"d":850,"r":0.001,"t":6,"s":"دیوار","u":"https://divar.ir/v/-/wawMaap6","note":"اجاره در فرم هزار تومان است. صفر فایل خام اصلاح شد. مبلغ نهایی نیازمند استعلام است.","age":6,"checked":true},{"id":3,"n":"شادآباد","a":55,"d":200,"r":12,"t":2,"s":"دیوار","u":"https://divar.ir/v/-/war8eS5j","note":"تبدیل در فرم ممنوع و در توضیحات مجاز درج شده. طبقه سوم بدون آسانسور. پذیرش مجرد نامعلوم.","age":10,"checked":true},{"id":12,"n":"شهران جنوبی","a":60,"d":1500,"r":15,"t":7,"s":"دیوار","u":"https://divar.ir/v/-/wayki-7o","note":"فقط زوج طبق متن آگهی، از سناریوی سکونت تک‌نفره کنار گذاشته شد.","age":17,"checked":true},{"id":13,"n":"شهران جنوبی","a":56,"d":2000,"r":0,"t":7,"s":"دیوار","u":"https://divar.ir/v/-/way0gAp1","note":"","age":20,"checked":false},{"id":14,"n":"شهران جنوبی","a":60,"d":1650,"r":0,"t":7,"s":"دیوار","u":"https://divar.ir/v/-/waxgPrI1","note":"","age":19,"checked":false},{"id":15,"n":"شهران جنوبی","a":60,"d":1500,"r":15,"t":7,"s":"دیوار","u":"https://divar.ir/v/-/wayIwvIo","note":"","age":20,"checked":false},{"id":16,"n":"شهران جنوبی","a":50,"d":1800,"r":0,"t":6,"s":"دیوار","u":"https://divar.ir/v/-/wawIcTfQ","note":"","age":10,"checked":false},{"id":17,"n":"شهران جنوبی","a":60,"d":1600,"r":30,"t":5,"s":"دیوار","u":"https://divar.ir/v/-/wavAbha7","note":"","age":1,"checked":false},{"id":18,"n":"شهران جنوبی","a":60,"d":1500,"r":15,"t":5,"s":"دیوار","u":"https://divar.ir/v/-/wavkGECr","note":"","age":15,"checked":false},{"id":19,"n":"شهران جنوبی","a":45,"d":1800,"r":0,"t":4,"s":"دیوار","u":"https://divar.ir/v/-/waucDsS0","note":"","age":13,"checked":false},{"id":20,"n":"شهران جنوبی","a":60,"d":2000,"r":18,"t":3,"s":"دیوار","u":"https://divar.ir/v/-/was4-av5","note":"","age":2,"checked":false},{"id":21,"n":"شهران جنوبی","a":60,"d":1600,"r":12,"t":3,"s":"دیوار","u":"https://divar.ir/v/-/watYy-xs","note":"","age":17,"checked":false},{"id":22,"n":"شهران جنوبی","a":60,"d":2000,"r":18,"t":3,"s":"دیوار","u":"https://divar.ir/v/-/watECM0i","note":"","age":1,"checked":false},{"id":24,"n":"شهران جنوبی","a":60,"d":1500,"r":33,"t":2,"s":"دیوار","u":"https://divar.ir/v/-/warEJej4","note":"","age":0,"checked":false},{"id":26,"n":"نارمک","a":57,"d":1400,"r":20,"t":7,"s":"دیوار","u":"https://divar.ir/v/-/way4Di-D","note":"","age":20,"checked":false},{"id":27,"n":"نارمک","a":60,"d":1850,"r":0,"t":7,"s":"دیوار","u":"https://divar.ir/v/-/way4QMwy","note":"","age":10,"checked":false},{"id":28,"n":"نارمک","a":60,"d":300,"r":25,"t":6,"s":"دیوار","u":"https://divar.ir/v/-/wawMbfIG","note":"مناسب دانشجو و زوج جوان. طبقه چهارم بدون آسانسور. مناسب بودن برای شاغل مجرد بررسی شود.","age":15,"checked":true},{"id":29,"n":"نارمک","a":60,"d":1000,"r":30,"t":5,"s":"دیوار","u":"https://divar.ir/v/-/wavQGZE7","note":"احتمال تکرار با دو آگهی دیگر","age":11,"checked":false},{"id":30,"n":"نارمک","a":50,"d":1000,"r":20,"t":5,"s":"دیوار","u":"https://divar.ir/v/-/wavYsUf3","note":"","age":15,"checked":false},{"id":32,"n":"نارمک","a":50,"d":700,"r":15,"t":5,"s":"دیوار","u":"https://divar.ir/v/-/wavsmMbD","note":"","age":18,"checked":false},{"id":34,"n":"نارمک","a":52,"d":1700,"r":0,"t":3,"s":"دیوار","u":"https://divar.ir/v/-/wasENkNt","note":"","age":7,"checked":false},{"id":43,"n":"جنت‌آباد جنوبی","a":55,"d":1550,"r":0,"t":8,"s":"دیوار","u":"https://divar.ir/v/-/wazotmXu","note":"","age":5,"checked":false},{"id":44,"n":"جنت‌آباد جنوبی","a":45,"d":1500,"r":0.1,"t":8,"s":"دیوار","u":"https://divar.ir/v/-/wazknLs-","note":"","age":25,"checked":false},{"id":45,"n":"جنت‌آباد جنوبی","a":56,"d":1100,"r":9,"t":7,"s":"دیوار","u":"https://divar.ir/v/-/wayk0i0v","note":"","age":16,"checked":false},{"id":46,"n":"جنت‌آباد جنوبی","a":60,"d":1000,"r":15,"t":7,"s":"دیوار","u":"https://divar.ir/v/-/wayUxtbT","note":"فقط به آقای مجرد","age":20,"checked":false},{"id":47,"n":"جنت‌آباد جنوبی","a":50,"d":1200,"r":6,"t":6,"s":"دیوار","u":"https://divar.ir/v/-/waxQ0EI0","note":"","age":20,"checked":false},{"id":48,"n":"جنت‌آباد جنوبی","a":50,"d":1450,"r":0,"t":6,"s":"دیوار","u":"https://divar.ir/v/-/wawk9Y0U","note":"","age":20,"checked":false},{"id":49,"n":"جنت‌آباد جنوبی","a":53,"d":1230,"r":21,"t":5,"s":"دیوار","u":"https://divar.ir/v/-/wavQHU2-","note":"","age":16,"checked":false},{"id":50,"n":"جنت‌آباد جنوبی","a":55,"d":1500,"r":0,"t":5,"s":"دیوار","u":"https://divar.ir/v/-/wav8GMIt","note":"","age":15,"checked":false},{"id":51,"n":"جنت‌آباد جنوبی","a":57,"d":1800,"r":0,"t":5,"s":"دیوار","u":"https://divar.ir/v/-/waw8hnXK","note":"","age":25,"checked":false},{"id":57,"n":"جنت‌آباد مرکزی","a":60,"d":800,"r":22,"t":8,"s":"دیوار","u":"https://divar.ir/v/-/wayY3WK6","note":"","age":17,"checked":false},{"id":58,"n":"جنت‌آباد مرکزی","a":50,"d":2000,"r":0,"t":8,"s":"دیوار","u":"https://divar.ir/v/-/wazwYN9Q","note":"","age":12,"checked":false},{"id":59,"n":"جنت‌آباد مرکزی","a":55,"d":1200,"r":18,"t":8,"s":"دیوار","u":"https://divar.ir/v/-/wazIXMrQ","note":"","age":12,"checked":false},{"id":60,"n":"جنت‌آباد مرکزی","a":60,"d":1500,"r":0,"t":8,"s":"دیوار","u":"https://divar.ir/v/-/waz0VKeM","note":"احتمال تکرار با آگهی بعدی","age":20,"checked":false},{"id":62,"n":"جنت‌آباد مرکزی","a":56,"d":1600,"r":0,"t":7,"s":"دیوار","u":"https://divar.ir/v/-/way02xBM","note":"همین واحد در شیپور هم هست","age":29,"checked":false},{"id":63,"n":"جنت‌آباد مرکزی","a":50,"d":1500,"r":18,"t":7,"s":"دیوار","u":"https://divar.ir/v/-/wayAGxuA","note":"","age":20,"checked":false},{"id":64,"n":"جنت‌آباد مرکزی","a":60,"d":1600,"r":0,"t":7,"s":"دیوار","u":"https://divar.ir/v/-/waygx0px","note":"","age":25,"checked":false},{"id":65,"n":"جنت‌آباد مرکزی","a":60,"d":500,"r":51,"t":7,"s":"دیوار","u":"https://divar.ir/v/-/waxsIToA","note":"زوج و مجرد در عنوان. هم‌پوشانی احتمالی با ردیف ۶۶.","age":7,"checked":true},{"id":67,"n":"جنت‌آباد مرکزی","a":56,"d":1000,"r":16,"t":6,"s":"دیوار","u":"https://divar.ir/v/-/waxcypyI","note":"","age":29,"checked":false},{"id":68,"n":"جنت‌آباد مرکزی","a":60,"d":2500,"r":0,"t":6,"s":"دیوار","u":"https://divar.ir/v/-/wawANQpl","note":"","age":10,"checked":false},{"id":69,"n":"جنت‌آباد مرکزی","a":60,"d":2650,"r":0,"t":6,"s":"دیوار","u":"https://divar.ir/v/-/wax4DBz2","note":"","age":6,"checked":false},{"id":70,"n":"جنت‌آباد مرکزی","a":60,"d":1500,"r":0,"t":3,"s":"دیوار","u":"https://divar.ir/v/-/was0M3RV","note":"در تیتر دوخوابه، در مشخصات یک‌خوابه","age":13,"checked":false},{"id":71,"n":"جنت‌آباد مرکزی","a":60,"d":2500,"r":0,"t":3,"s":"دیوار","u":"https://divar.ir/v/-/watQxU7d","note":"","age":10,"checked":false},{"id":76,"n":"جنت‌آباد شمالی","a":50,"d":1100,"r":0,"t":8,"s":"دیوار","u":"https://divar.ir/v/-/wazYKnxq","note":"","age":17,"checked":false},{"id":77,"n":"جنت‌آباد شمالی","a":60,"d":300,"r":45,"t":8,"s":"دیوار","u":"https://divar.ir/v/-/wazIIIoM","note":"خانواده و مجرد در عنوان. تخفیف عددی مشخص نشده.","age":17,"checked":true},{"id":78,"n":"جنت‌آباد شمالی","a":60,"d":2000,"r":0,"t":6,"s":"دیوار","u":"https://divar.ir/v/-/wavsOZVN","note":"","age":17,"checked":false},{"id":79,"n":"جنت‌آباد شمالی","a":60,"d":2050,"r":0,"t":5,"s":"دیوار","u":"https://divar.ir/v/-/wavsOjwN","note":"","age":20,"checked":false},{"id":80,"n":"جنت‌آباد شمالی","a":60,"d":2000,"r":0,"t":5,"s":"دیوار","u":"https://divar.ir/v/-/wavcmUqN","note":"","age":17,"checked":false},{"id":81,"n":"جنت‌آباد شمالی","a":40,"d":1350,"r":0,"t":3,"s":"دیوار","u":"https://divar.ir/v/-/was48fZI","note":"","age":15,"checked":false},{"id":82,"n":"جنت‌آباد شمالی","a":60,"d":500,"r":25,"t":3,"s":"دیوار","u":"https://divar.ir/v/-/wasUdAKK","note":"مجرد و دانشجو در توضیحات. اتاق دوم ندارد. سال ساخت دو ردیف متفاوت است.","age":22,"checked":true},{"id":88,"n":"نازی‌آباد","a":53,"d":600,"r":25,"t":8,"s":"دیوار","u":"https://divar.ir/v/-/wazg7gGn","note":"","age":10,"checked":false},{"id":89,"n":"نازی‌آباد","a":40,"d":400,"r":10,"t":8,"s":"دیوار","u":"https://divar.ir/v/-/wazkJCjn","note":"سوئیت همکف. استفاده مسکونی و پذیرش مجرد صریح است. کاربرد اداری هم ذکر شده. ابزار تبدیل فعال است، اما متن آگهی تبدیل را رد می‌کند.","age":25,"checked":true},{"id":90,"n":"نازی‌آباد","a":55,"d":550,"r":25,"t":7,"s":"دیوار","u":"https://divar.ir/v/-/wayYSwjo","note":"","age":5,"checked":false},{"id":91,"n":"نازی‌آباد","a":50,"d":1250,"r":0,"t":7,"s":"دیوار","u":"https://divar.ir/v/-/wayYS4Np","note":"","age":0,"checked":false},{"id":92,"n":"نازی‌آباد","a":50,"d":1250,"r":0,"t":6,"s":"دیوار","u":"https://divar.ir/v/-/waxkkraa","note":"","age":0,"checked":false},{"id":93,"n":"نازی‌آباد","a":60,"d":1000,"r":0,"t":6,"s":"دیوار","u":"https://divar.ir/v/-/waxITBXJ","note":"","age":31,"checked":false},{"id":94,"n":"نازی‌آباد","a":53,"d":500,"r":20,"t":6,"s":"دیوار","u":"https://divar.ir/v/-/wawkNGqe","note":"طبقه اول، آسانسور دارد. پذیرش مجرد نامعلوم.","age":7,"checked":true},{"id":95,"n":"نازی‌آباد","a":35,"d":1000,"r":0,"t":5,"s":"دیوار","u":"https://divar.ir/v/-/wawURZzX","note":"","age":17,"checked":false},{"id":96,"n":"نازی‌آباد","a":60,"d":1300,"r":0,"t":5,"s":"دیوار","u":"https://divar.ir/v/-/wavM_7Qs","note":"","age":11,"checked":false},{"id":97,"n":"نازی‌آباد","a":60,"d":1200,"r":0.1,"t":5,"s":"دیوار","u":"https://divar.ir/v/-/wav83oQ6","note":"","age":12,"checked":false},{"id":98,"n":"نازی‌آباد","a":53,"d":700,"r":10,"t":5,"s":"دیوار","u":"https://divar.ir/v/-/wauUa9Vz","note":"","age":18,"checked":false},{"id":99,"n":"نازی‌آباد","a":55,"d":900,"r":3,"t":5,"s":"دیوار","u":"https://divar.ir/v/-/wavAHBBC","note":"","age":15,"checked":false},{"id":100,"n":"نازی‌آباد","a":50,"d":1300,"r":0,"t":4,"s":"دیوار","u":"https://divar.ir/v/-/wauIbBcW","note":"","age":10,"checked":false},{"id":101,"n":"نازی‌آباد","a":55,"d":600,"r":10,"t":4,"s":"دیوار","u":"https://divar.ir/v/-/wau4gkIx","note":"در تیتر ۵۰ متر، در مشخصات ۵۵ متر","age":16,"checked":false},{"id":110,"n":"سعادت‌آباد","a":60,"d":950,"r":75,"t":8,"s":"دیوار","u":"https://divar.ir/v/-/wazg78B7","note":"","age":20,"checked":false},{"id":111,"n":"سعادت‌آباد","a":45,"d":3000,"r":0,"t":8,"s":"دیوار","u":"https://divar.ir/v/-/wazwaBUN","note":"","age":20,"checked":false},{"id":112,"n":"سعادت‌آباد","a":51,"d":2500,"r":15,"t":8,"s":"دیوار","u":"https://divar.ir/v/-/wazMZcVa","note":"","age":12,"checked":false},{"id":113,"n":"سعادت‌آباد","a":50,"d":3000,"r":0,"t":8,"s":"دیوار","u":"https://divar.ir/v/-/wazA3pfW","note":"","age":10,"checked":false},{"id":114,"n":"سعادت‌آباد","a":50,"d":2500,"r":15,"t":8,"s":"دیوار","u":"https://divar.ir/v/-/wazwmyps","note":"","age":10,"checked":false},{"id":115,"n":"سعادت‌آباد","a":60,"d":900,"r":70,"t":8,"s":"دیوار","u":"https://divar.ir/v/-/wazsWgxK","note":"","age":18,"checked":false},{"id":116,"n":"سعادت‌آباد","a":50,"d":3000,"r":0,"t":8,"s":"دیوار","u":"https://divar.ir/v/-/waygiNKc","note":"","age":16,"checked":false},{"id":117,"n":"سعادت‌آباد","a":60,"d":3000,"r":0,"t":8,"s":"دیوار","u":"https://divar.ir/v/-/wazEW8aj","note":"در تیتر ۵۴ متر، در مشخصات ۶۰ متر","age":5,"checked":false},{"id":118,"n":"سعادت‌آباد","a":60,"d":900,"r":70,"t":7,"s":"دیوار","u":"https://divar.ir/v/-/waycIuax","note":"","age":18,"checked":false},{"id":119,"n":"سعادت‌آباد","a":60,"d":1000,"r":65,"t":7,"s":"دیوار","u":"https://divar.ir/v/-/way42gFU","note":"","age":17,"checked":false},{"id":120,"n":"سعادت‌آباد","a":60,"d":900,"r":70,"t":7,"s":"دیوار","u":"https://divar.ir/v/-/waycGPGg","note":"","age":18,"checked":false},{"id":121,"n":"سعادت‌آباد","a":45,"d":3000,"r":0,"t":7,"s":"دیوار","u":"https://divar.ir/v/-/way8S0O7","note":"","age":11,"checked":false},{"id":122,"n":"سعادت‌آباد","a":50,"d":2950,"r":0,"t":7,"s":"دیوار","u":"https://divar.ir/v/-/wayQSxCI","note":"","age":11,"checked":false},{"id":123,"n":"سعادت‌آباد","a":45,"d":3000,"r":0,"t":7,"s":"دیوار","u":"https://divar.ir/v/-/wayEyMd6","note":"","age":11,"checked":false},{"id":124,"n":"سعادت‌آباد","a":45,"d":3000,"r":0,"t":7,"s":"دیوار","u":"https://divar.ir/v/-/wayACD3z","note":"","age":11,"checked":false},{"id":125,"n":"سعادت‌آباد","a":45,"d":3000,"r":0,"t":7,"s":"دیوار","u":"https://divar.ir/v/-/waycok_S","note":"","age":12,"checked":false},{"id":126,"n":"سعادت‌آباد","a":60,"d":4500,"r":0.1,"t":7,"s":"دیوار","u":"https://divar.ir/v/-/way4B9ll","note":"","age":10,"checked":false},{"id":127,"n":"سعادت‌آباد","a":55,"d":3000,"r":25,"t":6,"s":"دیوار","u":"https://divar.ir/v/-/wawI7Zj5","note":"","age":5,"checked":false},{"id":128,"n":"سعادت‌آباد","a":50,"d":3000,"r":0,"t":5,"s":"دیوار","u":"https://divar.ir/v/-/wav87b_3","note":"","age":20,"checked":false},{"id":129,"n":"سعادت‌آباد","a":60,"d":2500,"r":30,"t":4,"s":"دیوار","u":"https://divar.ir/v/-/wauQV7P3","note":"","age":5,"checked":false},{"id":130,"n":"سعادت‌آباد","a":55,"d":2500,"r":35,"t":2,"s":"دیوار","u":"https://divar.ir/v/-/warQpio4","note":"","age":7,"checked":false},{"id":142,"n":"زعفرانیه","a":45,"d":1450,"r":6,"t":4,"s":"دیوار","u":"https://divar.ir/v/-/wauUkZbF","note":"بدون اتاق خواب","age":10,"checked":false},{"id":148,"n":"نارمک","a":50,"d":1500,"r":5,"t":6,"s":"شیپور","u":"https://www.sheypoor.com/v/x-470584630.html","note":"","age":8,"checked":false},{"id":149,"n":"نارمک","a":55,"d":1000,"r":30,"t":5,"s":"شیپور","u":"https://www.sheypoor.com/v/x-470560524.html","note":"","age":7,"checked":false},{"id":154,"n":"جنت‌آباد جنوبی","a":60,"d":600,"r":30,"t":7,"s":"شیپور","u":"https://www.sheypoor.com/v/x-470606319.html","note":"","age":21,"checked":false},{"id":155,"n":"جنت‌آباد مرکزی","a":33,"d":250,"r":25,"t":6,"s":"شیپور","u":"https://www.sheypoor.com/v/x-470574649.html","note":"مدت عرضه در متن محدود به روز درج بوده. فقط برای مقایسه قیمت.","age":20,"checked":true},{"id":156,"n":"جنت‌آباد مرکزی","a":36,"d":250,"r":25,"t":4,"s":"شیپور","u":"https://www.sheypoor.com/v/x-470523935.html","note":"سوئیت طبقه اول. پذیرش مجرد نیازمند تأیید.","age":19,"checked":true},{"id":157,"n":"جنت‌آباد شمالی","a":55,"d":1500,"r":0,"t":6,"s":"شیپور","u":"https://www.sheypoor.com/v/x-470585964.html","note":"","age":25,"checked":false},{"id":158,"n":"جنت‌آباد مرکزی","a":63,"d":700,"r":40,"t":6,"s":"شیپور","u":"https://www.sheypoor.com/v/x-470580788.html","note":"","age":25,"checked":false},{"id":159,"n":"تولید دارو","a":46,"d":300,"r":13,"t":7,"s":"شیپور","u":"https://www.sheypoor.com/v/x-470606553.html","note":"بدون آسانسور. پذیرش مجرد نیازمند تأیید.","age":17,"checked":true},{"id":162,"n":"نارمک جنوبی","a":50,"d":2000,"r":0,"t":8,"s":"کیلید","u":"https://kilid.com/detail/3737584","note":"","age":0,"checked":false},{"id":168,"n":"جنت‌آباد جنوبی","a":60,"d":600,"r":30,"t":6,"s":"کیلید","u":"https://kilid.com/detail/3732923","note":"","age":22,"checked":false},{"id":170,"n":"جنت‌آباد شمالی","a":60,"d":1200,"r":0,"t":7,"s":"کیلید","u":"https://kilid.com/detail/3598061","note":"","age":17,"checked":false},{"id":171,"n":"شهران جنوبی","a":60,"d":2000,"r":0.01,"t":5,"s":"کیلید","u":"https://kilid.com/detail/3729891","note":"","age":15,"checked":false}];

  /* ---------- pure calculations (also used by the tests) ---------- */
  var EPS = 1e-7;
  function num(text) {
    var v = String(text).trim()
      .replace(/[۰-۹]/g, function (d) { return "۰۱۲۳۴۵۶۷۸۹".indexOf(d); })
      .replace(/[٠-٩]/g, function (d) { return "٠١٢٣٤٥٦٧٨٩".indexOf(d); })
      .replace(/[٫\/]/g, ".");
    if (/^\d{1,3}([,٬]\d{3})+(\.\d+)?$/.test(v)) v = v.replace(/[,٬]/g, "");
    return /^(\d+(\.\d{0,4})?|\.\d{1,4})$/.test(v) ? Number(v) : NaN;
  }
  function compute(v) {
    var cost = v.food + v.travel + v.health + v.phone + v.leisure + v.replacement + v.loan + v.shared / v.people;
    var rentShare = v.rent / v.people, depShare = v.deposit / v.people;
    var monthly = cost + rentShare, entry = depShare + v.moving;
    return {
      cost: cost, rentShare: rentShare, depShare: depShare, monthly: monthly, entry: entry,
      ceilNoSave: v.income - cost, ceil: v.income - cost - v.goal,
      left: v.income - monthly, after: v.income - monthly - v.goal,
      need: monthly + v.goal, cashGap: v.cash - entry,
      rentPct: v.income > 0 ? rentShare / v.income * 100 : null,
      costPct: v.income > 0 ? cost / v.income * 100 : null
    };
  }
  /* a listing against the reader's own numbers */
  function match(x, v) {
    var o = {}, k; for (k in v) o[k] = v[k];
    o.rent = x.r; o.deposit = x.d;
    var c = compute(o);
    c.x = x;
    c.excluded = (v.people === 1 && x.id === 12) || (v.people > 1 && x.id === 46);
    c.cashOk = c.cashGap >= -EPS;
    c.okNoSave = c.cashOk && c.left >= -EPS;
    c.okSave = c.cashOk && c.after >= -EPS;
    c.moreIncome = Math.max(0, -c.after);
    c.moreCash = Math.max(0, -c.cashGap);
    return c;
  }
  function cohort(v) {
    var all = ROWS.map(function (x) { return match(x, v); });
    return {
      all: all,
      cash: all.filter(function (c) { return c.cashOk; }).length,
      noSave: all.filter(function (c) { return c.okNoSave; }).length,
      save: all.filter(function (c) { return c.okSave; }).length,
      nearest: all.filter(function (c) { return !c.excluded; }).sort(function (a, b) {
        return a.moreCash - b.moreCash || a.moreIncome - b.moreIncome || a.entry - b.entry || a.x.id - b.x.id;
      })[0]
    };
  }
  var API = { num: num, compute: compute, match: match, cohort: cohort, rows: ROWS };
  if (typeof module !== "undefined" && module.exports) { module.exports = API; return; }
  root.DitomanTehranCalc = API;

  /* ---------- interface ---------- */
  var box = document.querySelector(".dtc#calculator");
  if (!box || box.getAttribute("data-ready")) return;
  box.setAttribute("data-ready", "1");
  var EN = box.getAttribute("data-lang") === "en";
  box.setAttribute("dir", EN ? "ltr" : "rtl");
  function T(fa, en) { return EN ? en : fa; }
  var nf = new Intl.NumberFormat(EN ? "en-US" : "fa-IR", { maximumFractionDigits: 3, useGrouping: false });
  function f(n) { return nf.format(Math.abs(n) < EPS ? 0 : n); }
  var UNIT = T("میلیون تومان", "M tomans");
  function M(n) { return f(n) + " " + UNIT; }
  function signed(n) { return Math.abs(n) < EPS ? T("سربه‌سر", "break-even") : f(Math.abs(n)) + " " + (n > 0 ? T("مازاد", "spare") : T("کسری", "short")); }
  var AREAS = { "شادآباد": "Shadabad", "شهران جنوبی": "South Shahran", "نارمک": "Narmak", "جنت‌آباد جنوبی": "South Jannat Abad", "جنت‌آباد مرکزی": "Central Jannat Abad", "جنت‌آباد شمالی": "North Jannat Abad", "نازی‌آباد": "Nazi Abad", "سعادت‌آباد": "Saadat Abad", "زعفرانیه": "Zaferaniyeh", "تولید دارو": "Towlid Daru", "نارمک جنوبی": "South Narmak" };
  var SRC = { "دیوار": "Divar", "شیپور": "Sheypoor", "کیلید": "Kilid" };
  var NOTES = {
    1: "Full-deposit lease, no monthly rent on the form.", 2: "The form shows 1,000 tomans of rent; the final amount needs confirming.", 3: "The form bars conversion but the text allows it. Third floor, no lift. Single tenants not confirmed.", 12: "Couples only, per the listing; left out of the one-person list.", 28: "Aimed at students and young couples. Fourth floor, no lift. Check whether a single employee is accepted.", 29: "May duplicate two other listings.", 46: "Single men only.", 60: "May duplicate the next listing.", 62: "The same unit also appears on Sheypoor.", 65: "Title says couples and singles. May overlap another row.", 70: "Title says two bedrooms, details say one.", 77: "Title says families and singles. No discount figure given.", 82: "Singles and students in the text. No second room. Two different build years.", 89: "Ground-floor studio. Residential use and single tenants stated; office use also mentioned. The text rules out conversion.", 94: "First floor with lift. Single tenants not confirmed.", 101: "Title says 50 m², details say 55 m².", 117: "Title says 54 m², details say 60 m².", 142: "No separate bedroom.", 155: "The text limits the offer to the posting day; for price comparison only.", 156: "First-floor studio. Single tenants not confirmed.", 159: "No lift. Single tenants not confirmed."
  };
  function area(n) { return EN ? AREAS[n] || n : n; }
  function src(n) { return EN ? SRC[n] || n : n; }
  var MONTHS = { 2: 23, 3: 24, 4: 25, 5: 26, 6: 27, 7: 28, 8: 29 };
  function day(t) { return EN ? MONTHS[t] + " Dec" : f(t) + " دی"; }
  function age(a) { return a === 0 ? T("نوساز", "new") : f(a) + T(" سال", " yrs"); }
  function rentText(r) { return r > 0 && r < 0.01 ? T("۱ هزار تومان (طبق فرم)", "1,000 tomans (form)") : r === 0 ? T("ندارد", "none") : M(r); }

  var DEF = { income: 30, cash: 500, goal: 3, deposit: 400, rent: 10, people: 1, food: 10, travel: 1.5, shared: 2, phone: 0.5, health: 2, leisure: 1, loan: 0, replacement: 1, moving: 20 };
  var PLAN_KEYS = ["food", "travel", "shared", "phone", "health", "leisure", "replacement"];
  var PLANS = [
    { n: T("اقتصادی", "Frugal"), t: 15, v: [10, 0.5, 2, 0.5, 1, 0.5, 0.5] },
    { n: T("متعارف", "Typical"), t: 18, v: [10, 1.5, 2, 0.5, 2, 1, 1] },
    { n: T("راحت‌تر", "Comfortable"), t: 24, v: [12, 3, 2, 0.5, 2, 3, 1.5] }
  ];
  var GROUPS = [
    [T("درآمد و پول شما", "Your income and money"), [["income", T("حقوق خالص ماهانه", "Monthly take-home pay")], ["cash", T("پول نقد و پس‌انداز موجود", "Cash and savings in hand")], ["goal", T("هدف پس‌انداز ماهانه", "Monthly savings goal")]]],
    [T("خانه (مبلغ کل واحد)", "The home (whole unit)"), [["deposit", T("مبلغ ودیعه", "Deposit")], ["rent", T("اجاره ماهانه", "Monthly rent")], ["people", T("تعداد ساکنان (با خودتان)", "Residents (including you)")]]],
    [T("خرج ماهانه", "Monthly spending"), [["food", T("خوراک", "Food")], ["travel", T("رفت‌وآمد", "Transport")], ["shared", T("شارژ و قبوض (کل واحد)", "Service charge and bills (whole unit)")], ["phone", T("اینترنت و تلفن", "Internet and phone")], ["health", T("پوشاک، بهداشت و درمان", "Clothing, hygiene, health")], ["leisure", T("ورزش، تفریح و معاشرت", "Sport, leisure, social life")], ["loan", T("اقساط و بدهی ماهانه", "Loan and debt payments")], ["replacement", T("تعمیر و جایگزینی وسایل", "Repairs and replacements")]]],
    [T("شروع زندگی مستقل", "Moving in"), [["moving", T("اسباب‌کشی و خرید لوازم", "Moving and initial purchases")]]]
  ];
  var EXAMPLES = [89, 3, 159, 94, 155, 156, 28, 82, 77, 65];

  /* events carry a name only: never an amount, a filter value or a listing */
  var sent = {};
  function track(name, once) {
    if (once && sent[name]) return;
    sent[name] = 1;
    if (location.hostname !== "ditoman.com") return;
    try { if (window.gtag) window.gtag("event", name, { page_lang: EN ? "en" : "fa" }); } catch (e) {}
    try { if (window.goatcounter && window.goatcounter.count) window.goatcounter.count({ path: name, title: name, event: true }); } catch (e) {}
  }

  function el(tag, attrs, kids) {
    var n = document.createElement(tag), k;
    for (k in attrs || {}) {
      if (k === "text") n.textContent = attrs[k];
      else if (k.slice(0, 2) === "on") n.addEventListener(k.slice(2), attrs[k]);
      else n.setAttribute(k, attrs[k]);
    }
    [].concat(kids || []).forEach(function (c) { if (c != null) n.append(c); });
    return n;
  }
  function P(text, cls) { return el("p", { text: text, class: cls || "" }); }
  function H(text) { return el("h3", { text: text }); }

  var inputs = {}, state = {}, shown = 6, criterion = "save", lastValid = null;
  var ui = el("div");
  box.append(ui);
  ui.append(P(T("همه مبلغ‌ها به «میلیون تومان» است؛ برای یک میلیون و پانصد هزار تومان ۱٫۵ بنویسید. اعداد فارسی و انگلیسی هر دو پذیرفته می‌شوند.", "All amounts are in million tomans: write 1.5 for 1,500,000 tomans. Persian and English digits both work.")));
  ui.append(P(T("🔒 محاسبه فقط در مرورگر خودتان انجام می‌شود؛ هیچ مبلغی ذخیره یا ارسال نمی‌شود.", "🔒 Everything is calculated in your browser; no amount is stored or sent."), "note-s"));

  /* scenarios */
  ui.append(H(T("سه سناریوی فرضی برای خرج غیر از اجاره", "Three hypothetical scenarios for non-rent spending")));
  var scen = el("div", { class: "scen" });
  PLANS.forEach(function (p, i) {
    scen.append(el("button", { type: "button", "data-plan": i, onclick: function () { PLAN_KEYS.forEach(function (k, j) { set(k, p.v[j]); }); track("calc_scenario"); update(); } },
      [el("b", { text: p.n }), el("small", { text: f(p.t) + " " + T("میلیون", "M") })]));
  });
  ui.append(scen, P(T("رقم سناریو برای یک نفر است و اجاره، قسط و پس‌انداز را در بر نمی‌گیرد؛ فرض دیتومان است، نه آمار. با هم‌خانه، سهم شما از شارژ و قبوض کمتر می‌شود.", "Each figure is for one person and leaves out rent, loans and saving. These are Ditoman's assumptions, not statistics. With flatmates your share of bills falls."), "note-s"));

  /* real examples from the article */
  ui.append(H(T("نمونه‌های واقعی مقاله را امتحان کنید", "Try the article's real examples")));
  var ex = el("select", { "aria-label": T("انتخاب آگهی نمونه", "Choose a sample listing") });
  ex.append(el("option", { value: "", text: T("یک آگهی را انتخاب کنید…", "Choose a listing…") }));
  EXAMPLES.forEach(function (id) {
    var x = ROWS.filter(function (r) { return r.id === id; })[0];
    ex.append(el("option", { value: id, text: area(x.n) + T("، ", ", ") + f(x.a) + T(" متر: ", " m²: ") + f(x.d) + " + " + f(x.r) }));
  });
  ex.append(el("option", { value: "share", text: T("هم‌خانه: ۷۵ متر، دو نفر: ۵۰۰ + ۲۵", "Flatmates: 75 m², two people: 500 + 25") }));
  ex.addEventListener("change", function () {
    if (!ex.value) return;
    if (ex.value === "share") { set("deposit", 500); set("rent", 25); set("people", 2); }
    else {
      var x = ROWS.filter(function (r) { return r.id === +ex.value; })[0];
      set("deposit", x.d); set("rent", x.r); set("people", 1);
    }
    track("calc_example"); update();
  });
  ui.append(ex, P(T("هر گزینه: ودیعه + اجاره ماهانه، به میلیون تومان. نمونه هم‌خانه از گزارش قیمت ۴ دی است و جزو ۹۹ ردیف نیست.", "Each option: deposit + monthly rent, in million tomans. The flatmate example comes from a price report of 25 December and is not one of the 99 rows."), "note-s"));

  /* inputs */
  GROUPS.forEach(function (g) {
    var fs = el("fieldset", {}, el("legend", { text: g[0] }));
    g[1].forEach(function (d) {
      var k = d[0], unit = k === "people" ? T("نفر", "people") : UNIT;
      var i = el("input", { type: "text", inputmode: k === "people" ? "numeric" : "decimal", autocomplete: "off", name: "dtc-" + k, id: "dtc-" + k });
      i.addEventListener("input", function () { ex.value = ""; track("calc_start", true); update(); });
      inputs[k] = i;
      fs.append(el("label", { for: "dtc-" + k }, [d[1], el("span", { class: "field" }, [i, el("em", { text: unit })])]));
    });
    ui.append(fs);
  });
  var err = el("p", { class: "err", role: "alert" });
  ui.append(err, el("div", { class: "row" }, el("button", { type: "button", "data-act": "reset", text: T("↺ بازنشانی محاسبه‌گر", "↺ Reset calculator"), onclick: function () { reset(); track("calc_reset"); } })));

  var results = el("div"), list = el("div"), compare = el("div");
  ui.append(results, compare, list);

  function set(k, v) { inputs[k].value = EN ? String(v) : String(v).replace(/\d/g, function (d) { return "۰۱۲۳۴۵۶۷۸۹"[d]; }).replace(".", "٫"); }

  function read() {
    var v = {}, bad = null;
    Object.keys(inputs).forEach(function (k) {
      var n = num(inputs[k].value);
      var wrong = !isFinite(n) || n < 0 || n > 100000 || (k === "people" && (n !== Math.floor(n) || n < 1 || n > 20));
      inputs[k].setAttribute("aria-invalid", String(wrong));
      inputs[k].parentNode.classList.toggle("bad", wrong);
      if (wrong && !bad) bad = k;
      v[k] = n;
    });
    if (bad) {
      var label = inputs[bad].closest("label").firstChild.textContent;
      err.textContent = bad === "people" ? T("تعداد ساکنان باید عددی صحیح از ۱ تا ۲۰ باشد.", "Residents must be a whole number from 1 to 20.")
        : num(inputs[bad].value) > 100000 ? T("«" + label + "» را به میلیون تومان بنویسید؛ مثلاً ۳۰ برای سی میلیون.", "Write “" + label + "” in million tomans, e.g. 30 for thirty million.")
          : T("در «" + label + "» یک عدد صفر یا بیشتر بنویسید.", "Enter zero or a positive number in “" + label + "”.");
      return null;
    }
    err.textContent = "";
    return v;
  }

  /* ---------- results ---------- */
  function kpi(label, value, sub, sign) {
    return el("div", { class: "kpi" }, [el("span", { text: label }), el("strong", { text: value, class: sign == null || Math.abs(sign) < EPS ? "" : sign < 0 ? "neg" : "pos" }), sub ? el("small", { text: sub }) : null]);
  }
  function verdict(c) {
    if (c.cashGap < -EPS && c.after < -EPS) return [false, T("هنوز نه: برای شروع " + M(-c.cashGap) + " و هر ماه " + M(-c.after) + " کم است.", "Not yet: " + M(-c.cashGap) + " short to move in and " + M(-c.after) + " short each month.")];
    if (c.cashGap < -EPS) return [false, T("خرج ماه جور است، اما برای شروع " + M(-c.cashGap) + " نقدینگی کم دارید.", "The month works, but you are " + M(-c.cashGap) + " short of the cash to move in.")];
    if (c.left < -EPS) return [false, T("پول شروع هست، اما هر ماه " + M(-c.left) + " کسری دارید.", "You can move in, but you would be " + M(-c.left) + " short each month.")];
    if (c.after < -EPS) return [false, T("خرج ماه پوشش داده می‌شود، اما برای هدف پس‌انداز " + M(-c.after) + " کم است.", "Spending is covered, but your savings goal is " + M(-c.after) + " short.")];
    return [true, T("بله؛ با این اعداد پول شروع، خرج ماه و پس‌انداز جور است.", "Yes: with these numbers, moving in, monthly spending and saving all fit.")];
  }
  function stackChart(v, c) {
    var parts = [[T("اجاره (سهم شما)", "Rent (your share)"), c.rentShare, "#090909"], [T("هزینه زندگی", "Living costs"), c.cost, "#192B78"]];
    var saved = Math.max(0, Math.min(v.goal, c.left));
    parts.push([T("پس‌انداز", "Saving"), saved, "#239F40"], [T("مانده آزاد", "Left over"), Math.max(0, c.after), "#FFD000"]);
    var total = Math.max(v.income, c.monthly) || 1;
    var bar = el("div", { class: "stack" }), leg = el("ul", { class: "legend" });
    parts.forEach(function (p) {
      var pct = v.income > 0 ? " · " + f(Math.round(p[1] / v.income * 100)) + T("٪", "%") : "";
      var li = el("li", {}, [el("span", {}, [el("i", { style: "background:" + p[2] }), p[0]]), el("b", { text: M(p[1]) + pct })]);
      if (p[1] > EPS) bar.append(el("button", { type: "button", style: "width:" + (p[1] / total * 100) + "%;background:" + p[2], "aria-label": p[0] + ": " + M(p[1]) + pct, title: p[0] + ": " + M(p[1]),
        onclick: function () { [].forEach.call(leg.children, function (x) { x.classList.toggle("on", x === li); }); } }));
      leg.append(li);
    });
    var out = [H(T("درآمد شما کجا می‌رود؟", "Where does your income go?")), bar, leg];
    if (c.left < -EPS) out.push(P(T("خرج ماه از درآمد " + M(-c.left) + " بیشتر است؛ طول نوار کل خرج را نشان می‌دهد.", "Spending exceeds income by " + M(-c.left) + "; the bar shows total spending."), "neg"));
    return out;
  }
  function summaryText(v, c) {
    var co = cohort(v);
    return [T("نتیجه من در محاسبه‌گر دیتومان (میلیون تومان)", "My result from the Ditoman calculator (million tomans)"),
      T("حقوق ماهانه: ", "Monthly pay: ") + f(v.income) + T(" | نقدینگی: ", " | Cash: ") + f(v.cash),
      T("ودیعه و اجاره: ", "Deposit and rent: ") + f(v.deposit) + " + " + f(v.rent) + T(" | ساکنان: ", " | Residents: ") + f(v.people),
      T("کل هزینه ماهانه من: ", "My total monthly cost: ") + f(c.monthly),
      T("پایان ماه: ", "End of month: ") + signed(c.left) + T(" | پس از پس‌انداز: ", " | After saving: ") + signed(c.after),
      T("حداقل حقوق لازم: ", "Minimum pay needed: ") + f(c.need) + T(" | نقدینگی لازم: ", " | Cash needed: ") + f(c.entry),
      T("آگهی‌های سازگار در نمونه ۹۹تایی: ", "Compatible listings among 99: ") + f(co.save) + T(" (با پس‌انداز)، ", " (with saving), ") + f(co.noSave) + T(" (بدون پس‌انداز)", " (without)"),
      "https://ditoman.com/independent-living-tehran-30m-salary" + (EN ? ".en" : "") + ".html#calculator"].join("\n");
  }
  function copy(text, done) {
    function fallback() {
      var t = el("textarea", { readonly: "", style: "position:fixed;opacity:0" }); t.value = text; document.body.append(t); t.select();
      var ok = false; try { ok = document.execCommand("copy"); } catch (e) {}
      t.remove(); done(ok);
    }
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(text).then(function () { done(true); }, fallback);
    else fallback();
  }
  var live = el("div", { class: "dtc-live" });

  function drawResults(v, c) {
    var vd = verdict(c);
    var panel = el("div", { class: "panel" });
    panel.append(P(vd[1], "verdict" + (vd[0] ? "" : " no")));
    var ceilText = c.ceil < -EPS ? T("صفر", "zero") : M(c.ceil);
    panel.append(el("div", { class: "kpis" }, [
      kpi(T("حداکثر اجاره قابل پرداخت (با پس‌انداز)", "Most rent you can pay (with saving)"), ceilText, v.people > 1 ? T("سهم شما؛ کل واحد ", "your share; whole unit ") + f(Math.max(0, c.ceil) * v.people) : c.ceil < -EPS ? T("بدون اجاره هم ", "even rent-free, ") + f(-c.ceil) + T(" کسری", " short") : "", c.ceil),
      kpi(T("حداکثر اجاره بدون پس‌انداز", "Most rent without saving"), c.ceilNoSave < -EPS ? T("صفر", "zero") : M(c.ceilNoSave), "", c.ceilNoSave),
      kpi(T("کل هزینه ماهانه", "Total monthly cost"), M(c.monthly), T("اجاره و خرج", "rent and spending")),
      kpi(T("مانده یا کسری پایان ماه", "End-of-month balance"), signed(c.left), UNIT, c.left),
      kpi(T("مانده پس از پس‌انداز", "Balance after saving"), signed(c.after), UNIT, c.after),
      kpi(T("حداقل حقوق موردنیاز", "Minimum pay needed"), M(c.need), T("با هدف پس‌انداز", "with savings goal")),
      kpi(T("نقدینگی لازم برای شروع", "Cash needed to move in"), M(c.entry), T("ودیعه + هزینه اولیه", "deposit + start-up costs")),
      kpi(T("کسری یا مازاد پول پیش", "Deposit cash gap or surplus"), signed(c.cashGap), UNIT, c.cashGap),
      kpi(T("سهم هر نفر از اجاره", "Rent per person"), M(c.rentShare), f(v.people) + T(" نفر", " resident(s)")),
      kpi(T("سهم هر نفر از ودیعه", "Deposit per person"), M(c.depShare), T("شارژ و قبوض: ", "bills: ") + f(v.shared / v.people)),
      kpi(T("درصد درآمد برای اجاره", "Income going to rent"), c.rentPct == null ? "—" : f(Math.round(c.rentPct)) + T("٪", "%")),
      kpi(T("درصد درآمد برای زندگی", "Income going to living costs"), c.costPct == null ? "—" : f(Math.round(c.costPct)) + T("٪", "%"), T("بدون اجاره", "excluding rent"))
    ]));
    stackChart(v, c).forEach(function (n) { panel.append(n); });
    var msg = el("p", { class: "note-s", role: "status" });
    var actions = el("div", { class: "row" });
    function copyBtn() {
      copy(summaryText(v, c), function (ok) { msg.textContent = ok ? T("خلاصه نتیجه کپی شد.", "Summary copied.") : T("کپی نشد؛ متن را دستی انتخاب کنید.", "Could not copy."); });
      track("calc_copy");
    }
    actions.append(el("button", { type: "button", class: "primary", "data-act": "copy", text: T("📋 کپی خلاصه نتیجه", "📋 Copy summary"), onclick: copyBtn }));
    actions.append(el("button", { type: "button", "data-act": "share", text: T("↗ اشتراک‌گذاری", "↗ Share"), onclick: function () {
      track("calc_share");
      if (navigator.share) navigator.share({ text: summaryText(v, c) }).catch(function () {});
      else copyBtn();   // no address carries the amounts: without a share sheet the text is copied
    } }));
    panel.append(el("p"), actions, msg);
    results.replaceChildren(H(T("نتیجه شما، برای هر نفر", "Your result, per person")), panel);
    live.replaceChildren(el("span", { text: T("پس از پس‌انداز: ", "After saving: ") + signed(c.after) + (Math.abs(c.after) < EPS ? "" : " " + T("میلیون", "M")) }),
      el("span", { text: T("حقوق لازم: ", "Pay needed: ") + f(c.need) }));
  }

  /* ---------- salaries ---------- */
  function drawCompare(v) {
    var wages = [20, 30, 40, 50, 60];
    if (wages.indexOf(v.income) < 0) wages = wages.concat(v.income).sort(function (a, b) { return a - b; });
    var rows = wages.map(function (w) {
      var o = {}, k; for (k in v) o[k] = v[k]; o.income = w;
      return { w: w, c: compute(o), n: cohort(o).save };
    });
    var max = Math.max.apply(null, rows.map(function (r) { return Math.abs(r.c.after); }).concat(1));
    var bars = el("div", { class: "bars" }), note = el("p", { class: "note-s", role: "status" });
    var tb = el("tbody");
    rows.forEach(function (r) {
      var mine = r.w === v.income, label = f(r.w) + (mine ? T(" (شما)", " (you)") : "");
      bars.append(el("button", { type: "button", "data-wage": r.w, "aria-pressed": "false", onclick: function () {
        note.textContent = T("با حقوق " + M(r.w) + ": سقف اجاره " + (r.c.ceil < 0 ? "صفر" : M(r.c.ceil)) + "، پس از پس‌انداز " + signed(r.c.after) + "، " + f(r.n) + " آگهی سازگار.", "On " + M(r.w) + ": rent ceiling " + (r.c.ceil < 0 ? "zero" : M(r.c.ceil)) + ", after saving " + signed(r.c.after) + ", " + f(r.n) + " compatible listings.");
      } }, [el("span", { text: label }), el("span", { class: "track" }, el("i", { style: "width:" + (Math.abs(r.c.after) / max * 100) + "%;background:" + (r.c.after < -EPS ? "#C44B27" : "#239F40") })), el("span", { class: "val" + (r.c.after < -EPS ? " neg" : ""), text: signed(r.c.after) })]));
      tb.append(el("tr", mine ? { class: "me" } : {}, [el("td", { text: label }), el("td", { class: r.c.ceil < -EPS ? "neg" : "", text: r.c.ceil < -EPS ? f(-r.c.ceil) + T(" کسری", " short") : f(r.c.ceil) }),
        el("td", { class: r.c.after < -EPS ? "neg" : "", text: signed(r.c.after) }), el("td", { text: f(r.n) })]));
    });
    var head = el("tr");
    [T("حقوق", "Pay"), T("سقف اجاره", "Rent ceiling"), T("مانده پس از پس‌انداز", "After saving"), T("آگهی سازگار", "Listings that fit")].forEach(function (t) { head.append(el("th", { scope: "col", text: t })); });
    compare.replaceChildren(H(T("مقایسه درآمدها با مخارج شما", "Compare salaries with your spending")),
      P(T("مانده ماهانه پس از اجاره انتخابی، خرج و پس‌انداز؛ سبز مازاد و مسی کسری است. روی هر نوار بزنید.", "Monthly balance after your chosen rent, spending and saving: green is spare, copper is short. Tap a bar."), "note-s"),
      bars, note, el("table", {}, [el("thead", {}, head), tb]), P(T("مبالغ به میلیون تومان. ستون آخر از ۹۹ ردیف، با نقدینگی فعلی شما و با احتساب پس‌انداز.", "Million tomans. Last column: of 99 rows, with your cash and after saving."), "note-s"));
  }

  /* ---------- listings ---------- */
  var F = {};
  function select(key, label, options) {
    var s = el("select", { id: "dtc-f-" + key });
    options.forEach(function (o) { s.append(el("option", { value: o[0], text: o[1] })); });
    s.addEventListener("change", function () {
      if (key === "mode") set("people", +s.value);
      if (key === "crit") criterion = s.value;
      shown = 6; track("calc_filter", true); update();
    });
    F[key] = s;
    return el("label", { for: "dtc-f-" + key }, [label, s]);
  }
  function numberFilter(key, label, unit) {
    var i = el("input", { type: "text", inputmode: "decimal", autocomplete: "off", id: "dtc-f-" + key, placeholder: T("بدون محدودیت", "no limit") });
    i.addEventListener("input", function () { shown = 6; track("calc_filter", true); update(); });
    F[key] = i;
    return el("label", { for: "dtc-f-" + key }, [label, el("span", { class: "field" }, [i, el("em", { text: unit })])]);
  }
  var areas = ROWS.map(function (x) { return x.n; }).filter(function (n, i, a) { return a.indexOf(n) === i; });
  var fsF = el("fieldset", {}, el("legend", { text: T("آگهی‌های واقعی متناسب با شما", "Real listings that fit you") }));
  fsF.append(select("crit", T("نمایش", "Show"), [["save", T("سازگار، با پس‌انداز", "Fits, after saving")], ["nosave", T("سازگار، بدون پس‌انداز", "Fits, before saving")], ["cash", T("فقط پول شروع کافی", "Enough cash to move in")], ["all", T("همه آگهی‌ها", "All listings")]]));
  fsF.append(select("area", T("محله", "Neighbourhood"), [["", T("همه محله‌ها", "All areas")]].concat(areas.map(function (n) { return [n, area(n)]; }))));
  fsF.append(select("mode", T("نوع زندگی", "Living arrangement"), [["1", T("مستقل (تنها)", "Alone")], ["2", T("یک هم‌خانه (دو نفر)", "One flatmate")], ["3", T("دو هم‌خانه (سه نفر)", "Two flatmates")]]));
  fsF.append(numberFilter("minm", T("حداقل متراژ", "Minimum size"), T("متر", "m²")));
  fsF.append(numberFilter("maxm", T("حداکثر متراژ", "Maximum size"), T("متر", "m²")));
  fsF.append(numberFilter("maxd", T("حداکثر ودیعه", "Maximum deposit"), UNIT));
  fsF.append(numberFilter("maxr", T("حداکثر اجاره", "Maximum rent"), UNIT));
  var listOut = el("div");
  list.append(fsF, listOut);

  function card(c, v) {
    var x = c.x, ok = c.okSave && !c.excluded;
    var dl = el("dl");
    [[T("متراژ", "Size"), f(x.a) + T(" متر", " m²")], [T("سن بنا", "Age"), age(x.age)], [T("ودیعه", "Deposit"), M(x.d)], [T("اجاره", "Rent"), rentText(x.r)],
      [T("نقد لازم", "Cash needed"), f(c.entry)], [T("پس از پس‌انداز", "After saving"), signed(c.after)]].forEach(function (p) { dl.append(el("div", {}, [el("dt", { text: p[0] }), el("dd", { text: p[1] })])); });
    var note = x.note ? (EN ? NOTES[x.id] : x.note) : "";
    return el("div", { class: "card-l" + (ok ? " ok" : "") }, [
      el("h4", { text: area(x.n) + " · " + day(x.t) + " · " + src(x.s) }), dl,
      P((x.checked ? T("مبلغ در صفحه آگهی بررسی شده. ", "Amount checked on the listing page. ") : T("مبلغ از فایل گردآوری است. ", "Amount from the collection file. ")) + (note || ""), "note-s"),
      el("div", { class: "row" }, [
        el("button", { type: "button", text: T("انتخاب برای محاسبه", "Use in calculator"), onclick: function () { set("deposit", x.d); set("rent", x.r); ex.value = ""; track("calc_listing_use"); update(); results.scrollIntoView({ block: "start" }); } }),
        el("a", { href: x.u, target: "_blank", rel: "noopener noreferrer nofollow", text: T("آگهی اصلی ↗", "Original listing ↗"), onclick: function () { track("calc_listing_open"); } })])]);
  }
  function drawList(v) {
    var co = cohort(v), crit = criterion;
    function lim(k) { var t = F[k].value.trim(); if (!t) return null; var n = num(t); F[k].parentNode.classList.toggle("bad", !isFinite(n)); return isFinite(n) ? n : null; }
    var mn = lim("minm"), mx = lim("maxm"), md = lim("maxd"), mr = lim("maxr"), ar = F.area.value;
    F.mode.value = v.people <= 3 ? String(v.people) : "";
    var filtered = co.all.filter(function (c) {
      var x = c.x;
      return !c.excluded && (!ar || x.n === ar) && (mn == null || x.a >= mn) && (mx == null || x.a <= mx) && (md == null || x.d <= md) && (mr == null || x.r <= mr);
    });
    var out = filtered.filter(function (c) { return crit === "all" || (crit === "cash" ? c.cashOk : crit === "nosave" ? c.okNoSave : c.okSave); })
      .sort(function (a, b) { return a.moreCash - b.moreCash || a.moreIncome - b.moreIncome || a.x.r - b.x.r || a.x.d - b.x.d || a.x.id - b.x.id; });
    var kids = [el("div", { class: "kpis", "data-counts": "" }, [
      kpi(T("پول شروع کافی", "Enough cash to start"), f(co.cash), T("از ۹۹ مورد", "of 99")),
      kpi(T("قابل پرداخت پیش از پس‌انداز", "Affordable before saving"), f(co.noSave), T("از ۹۹ مورد", "of 99")),
      kpi(T("قابل پرداخت پس از پس‌انداز", "Affordable after saving"), f(co.save), T("از ۹۹ مورد", "of 99")),
      kpi(T("در این فهرست", "In this list"), f(out.length), T("با فیلترهای شما", "with your filters"))])];
    if (v.people > 1) kids.push(P(T("هزینه‌ها به‌طور مساوی تقسیم شده؛ ظرفیت واحد و رضایت مالک برای هم‌خانه تأیید نشده است.", "Costs are split equally; capacity and the landlord's consent for flatmates are not confirmed."), "note-s"));
    if (!out.length) {
      var near = filtered.slice().sort(function (a, b) { return a.moreCash - b.moreCash || a.moreIncome - b.moreIncome || a.entry - b.entry; })[0];
      if (!near) kids.push(P(T("با این فیلترها آگهی‌ای در نمونه نیست؛ فیلترها را بازتر کنید.", "No listing in the sample matches these filters; widen them."), "verdict no"));
      else {
        var needs = [];
        if (near.moreCash > EPS) needs.push(T(M(near.moreCash) + " نقدینگی بیشتر", M(near.moreCash) + " more cash"));
        if (crit === "save" && near.moreIncome > EPS) needs.push(T(M(near.moreIncome) + " درآمد ماهانه بیشتر", M(near.moreIncome) + " more monthly pay"));
        if (crit === "nosave" && -near.left > EPS) needs.push(T(M(-near.left) + " درآمد ماهانه بیشتر", M(-near.left) + " more monthly pay"));
        kids.push(P(T("هیچ موردی با این شرایط جور نشد. نزدیک‌ترین گزینه به " + needs.join(" و ") + " نیاز دارد:", "Nothing fits yet. The nearest option needs " + needs.join(" and ") + ":"), "verdict no"));
        kids.push(el("div", { class: "cards", "data-nearest": "" }, card(near, v)));
      }
    } else {
      var cards = el("div", { class: "cards" });
      out.slice(0, shown).forEach(function (c) { cards.append(card(c, v)); });
      kids.push(cards);
      if (out.length > shown) kids.push(el("p"), el("button", { type: "button", "data-act": "more", text: T("نمایش موارد بیشتر (", "Show more (") + f(out.length - shown) + ")", onclick: function () { shown += 8; update(); } }));
    }
    kids.push(P(T("آگهی‌ها مربوط به ۲ تا ۸ دی ۱۴۰۵ است و ارقام، پیشنهاد آگهی‌دهنده است نه مبلغ قرارداد. موجود بودن خانه و پذیرش مستأجر تأیید نشده؛ پیش از هر اقدامی استعلام کنید. این نمونه میانگین محله یا شهر نیست.", "Listings date from 23–29 December 2026 and show asking figures, not contract prices. Availability and tenant acceptance are not confirmed; check before acting. The sample is not an area or city average."), "note-s"));
    listOut.replaceChildren.apply(listOut, kids);
  }

  function update() {
    var v = read();
    [].forEach.call(box.querySelectorAll("[data-plan]"), function (b) {
      var p = PLANS[+b.getAttribute("data-plan")];
      b.setAttribute("aria-pressed", String(!!v && PLAN_KEYS.every(function (k, j) { return v[k] === p.v[j]; })));
    });
    results.hidden = compare.hidden = list.hidden = live.hidden = !v;
    if (!v) return;
    lastValid = v;
    var c = compute(v);
    drawResults(v, c); drawCompare(v); drawList(v);
  }
  function reset() {
    Object.keys(DEF).forEach(function (k) { set(k, DEF[k]); });
    ["area", "minm", "maxm", "maxd", "maxr"].forEach(function (k) { F[k].value = ""; });
    F.crit.value = criterion = "save"; ex.value = ""; shown = 6;
    update();
  }

  /* related reading */
  var suf = EN ? ".en.html" : ".html";
  var rel = el("div", { class: "related" });
  [["youth-independence-leaving-parental-home-iran", T("گزارش", "Report"), T("چرا ترک خانه والدین سخت‌تر شده است؟", "Why is leaving the parental home harder?")],
    ["rent-or-buy-home-iran", T("مسکن", "Housing"), T("خرید خانه یا اجاره؟", "Buy a home or rent?")],
    ["savings-goal-calculator", T("ابزار", "Tool"), T("محاسبه‌گر هدف پس‌انداز", "Savings goal calculator")],
    ["prices", T("ابزارهای دیتومان", "Ditoman tools"), T("قیمت‌های لحظه‌ای و ابزارهای مالی", "Live prices and money tools")]].forEach(function (r) {
    rel.append(el("a", { href: r[0] + suf, onclick: function () { track("calc_related_click"); } }, [el("small", { text: r[1] }), r[2]]));
  });
  ui.append(live, H(T("ادامه مسیر در دیتومان", "Keep going on Ditoman")), rel);

  reset();
  var cta = document.querySelectorAll('a.dtc-go');
  [].forEach.call(cta, function (a) { a.addEventListener("click", function () { track("calc_cta_click"); }); });
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (en) { if (en.some(function (x) { return x.isIntersecting; })) { track("calc_view", true); io.disconnect(); } });
    io.observe(box);
  }
  /* a direct link to #calculator: the block grew after the browser jumped, so jump again */
  if (location.hash === "#calculator") window.addEventListener("load", function () { box.scrollIntoView(); });
})(typeof window !== "undefined" ? window : this);
