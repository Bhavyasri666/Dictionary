Python 3.7.6 (tags/v3.7.6:43364a7ae0, Dec 19 2019, 00:42:30) [MSC v.1916 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
>>> #dicti{}
>>> a={"year":2026,"month":5}
>>> print(a)
{'year': 2026, 'month': 5}
>>> type(a)
<class 'dict'>
>>> b={"year","month"}
>>> type(b)
<class 'set'>
>>> a.keys()
dict_keys(['year', 'month'])
>>> a.values()
dict_values([2026, 5])
>>> a.items()
dict_items([('year', 2026), ('month', 5)])
>>> a={"name":"pooja","mailid":"bhavya@10.com"}
>>> a.update({"mobileno":999991000})
>>> a
{'name': 'pooja', 'mailid': 'bhavya@10.com', 'mobileno': 999991000}
>>> a.update({"year:2026,"month":5})
	  
SyntaxError: invalid syntax
>>> a
{'name': 'pooja', 'mailid': 'bhavya@10.com', 'mobileno': 999991000}
>>> a.update({"year":2026,"month":5})
>>> a
{'name': 'pooja', 'mailid': 'bhavya@10.com', 'mobileno': 999991000, 'year': 2026, 'month': 5}
>>> a={"year":2026,"month":"may"}
>>> a.setdefault("date",2)
2
>>> a
{'year': 2026, 'month': 'may', 'date': 2}
>>> a.pop("year")
2026
>>> a.popitem()
('date', 2)
>>> a
{'month': 'may'}
>>> a={"time":1,"min":3,"sec":4}
>>> a.copy()
{'time': 1, 'min': 3, 'sec': 4}
>>> a["time"]
1
>>> a.get("min")
3
>>> a
{'time': 1, 'min': 3, 'sec': 4}
>>> b=a
>>> b
{'time': 1, 'min': 3, 'sec': 4}
>>> a={"name":"bhavya","city":"vid"}
>>> a.clear()
>>> a
{}
>>> b={}
>>> b.update({"course":"python"})
>>> b
{'course': 'python'}
>>> a={"name":"bhavya","city":"vjd","name":"bhavya"}
>>> print(a)
{'name': 'bhavya', 'city': 'vjd'}
>>> a={"name":"bhavya","city":"vjd","name":"priya"}
>>> print(a)
{'name': 'priya', 'city': 'vjd'}
>>> details={"idnos":[10,20,30],"names":["vara","ravali","appu"],"marks":[70,80,90]}
>>> type(details)
<class 'dict'>
>>> details.keys()
dict_keys(['idnos', 'names', 'marks'])
>>> details.values()
dict_values([[10, 20, 30], ['vara', 'ravali', 'appu'], [70, 80, 90]])
>>> details.items()
dict_items([('idnos', [10, 20, 30]), ('names', ['vara', 'ravali', 'appu']), ('marks', [70, 80, 90])])
>>> 