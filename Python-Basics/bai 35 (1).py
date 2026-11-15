import datetime
class Transaction:
    def __init__(self,amount,category,trans_type,note=""):
        self.amount= amount
        self.category=category
        self.trans_type=trans_type
        self.note=note
        self.date=datetime.datetime.now().strftime("%d/%m/%Y %H: %M")
    def __str__(self):
        icon="🟢" if self.trans_type == "Thu" else "🔴"
        sign="+" if self.trans_type == "Thu" else "-"
        return f"{icon} {self.trans_type} {sign} {self.amount} vnd | danh mục : {self.category} | ghi chú: {self.note} | {self.date}"
class Transaction_manager:
    def __init__(self):
        self.transactions=[]
    def add_transaction(self,amount,category,trans_type,note=""):
        trans=Transaction(amount,category,trans_type,note)
        self.transactions.append(trans)
        print(f"đã ghi nhận : {trans_type} {amount} vnd {category}")
    def showhistory(self):
        print("\n lịch sử thu chi ")
        if not self.transactions:
            print("chưa có dao dịch nào được ghi nhận")
            return
        for i,t in enumerate(self.transactions,1):
            print(f"{i}. {t}")
    def calculate(self):
        tongthu=sum(t.amount for t in self.transactions if t.trans_type=="Thu")
        tongchi= sum(t.amount for t in self.transactions if t.trans_type=="Chi")
        conlai=tongthu-tongchi
        print("\n báo cáo tài chính")
        print(f"tổng tiền thu: {tongthu}")
        print(f"tổng chi là: {tongchi}")
        print(f"số tiền còn lại {conlai}")
        if conlai>0:
            print("tài chính đang ổn định")
        else:
            print("hãy cân đối lại tài chính")
def chuongtrinhchinh():
    manager = Transaction_manager()
    while True:
        print("trương trình quản lý chi tiêu")
        print("1. xem lịch sử giao dịch")
        print("2. thêm khoản thu chi")
        print("3. xem báo cáo")
        print("4. thoát")
        luachon=int(input("chọn 1 trong 4 "))
        if luachon ==1:
           manager.showhistory() 
        elif luachon==2:
            print("\n thêm giao dịch")
            print("1.khoản thu")
            print("2.khoản chi")
            loaigiaodich=int(input("chọn loại giao dịch "))
            if loaigiaodich==1:
                type="Thu"
            elif loaigiaodich==2:
                type="Chi"
            else:
                print("lựa chọn không hợp lệ")
                continue 
            try: 
                sotien=float(input("nhập số tiền(vnd) "))
                if sotien <= 0:
                    print("số tiền phải lớn hơn 0")
                    continue 
            except ValueError:
                print("vui lòng nhập số hợp lệ")
                continue 
            category=input("nhập danh mục chi tiêu: ").strip()
            if not category:
                category= " khác"
            note=input("ghi chú thêm(không bắt buộc)").strip()
            manager.add_transaction( sotien,category,type,note)
        elif luachon==3:
            manager.calculate()
        elif luachon==4:
            print("thoát chương trình ")
            break 
        else:
            print("lựa chọn không hợp lệ, hãy thử lai")
            
chuongtrinhchinh()            
            


        
    
        
        
        
        
    