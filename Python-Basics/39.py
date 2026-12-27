#chương trình nhập vào thông tin các bạn hs trong lớp
#tên, tuổi, giới tính,điểm,
name=input("hãy nhập tên của bạn : ")
age=""
age_input=""
lodochu=True
if name=="khiet":
    print("xin chào")
else:
    print("tạm biệt")
try: 
    age_input=input("nhập tuổi của bạn")
    loidochu=True
    age=float(age_input)
    loidochu=False
    age = int(age_input)
    
    if age < 15:
        print("chưa đủ tuổi")
    else:
        print("đã đủ tuổi")
    gioitinh=input("nhập giới tính của bạn")
    print(gioitinh)
    if gioitinh=="nam":
        gt=True
    if gioitinh=="nữ":
        gt=False
    print(gt)    
    print(type(gt) )
    loidochu=True
    diemhoctap=float(input("nhâp điểm học tập của bạn"))
    diemhanhkiem=int(input("nhập điểm hạnh kiểm"))
    print(type(diemhoctap),type(diemhanhkiem))
    ti_le=(diemhoctap/diemhanhkiem)
    print(ti_le)
    print(diemhoctap/diemhanhkiem))
    
except ZeroDivisionError:
    print("ko đc nhập điểm hạnh kiểm là 0")
    
    #đây là lỗi khi được sinh ra khi biến có kiểu dữ liệu không khớp với giá trị(vd: kiểu dữ liệu in nhưng có gtri str),
    #khi có nhieuf lệnh except , python sẽ chọn lệnh except đầu tiên mà khớp với lỗi xảy ra
except TypeError:
    print("chữ thì không tính tóan được")    
except ValueError:
    
    if loidochu:
        print("bạn nhập chữ thay vì số")
    else:
        print("bạn nhập số thực thay vì số nguyên")
    
except NameError:
    print("bạn phải nhập giới tính nam & nữ, không được bỏ trống hoặc nhập gtri khác")
except Exception as e:
    print("có lỗi xảy ra :",e,type(e).__name__)

else:
    print("cảm ơn bạn đã nhập tuổi của mình")
finally:
    print("đây là dòng phải in ra được trong mọi trường hợp")    
