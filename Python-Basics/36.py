import random
class Flashcard:
    def __init__(self,question, answer):
        self.question= question
        self.answer=answer.strip().lower()
    def checkanswer(self,useranswer):
        return useranswer.strip().lower()==self.answer
class QuizManager:
    def __init__(self,title="mặc định"):
        self.title=title
        self.deck=[]
    def add_flashcard(self,question, answer):
        flashcard=Flashcard(question,answer)
        self.deck.append(flashcard)
        print(f"đã thêm thẻ: {question}")
    def showdeck(self):
        print("\n DANH SÁCH CÁC CÂU HỎI")
        if not self.deck:
            print("chưa có câu hỏi nào")
            return 
        for i,card in enumerate(self.deck,1):
            print(f"{i}. câu hỏi: {card.question} | đáp án : {card.answer}")
    def startquiz(self):   
        if not self.deck:
            print("không có câu hỏi nào để kiểm tra")
            return 
        print("\n bắt đầu kiểm tra")
        score=0
        total=len(self.deck)
        shuffledeck=self.deck.copy()
        random.shuffle(shuffledeck)
        for i,card in enumerate(shuffledeck,1):
            print(f"{i}/{total} câu hỏi: {card.question}")
            user_answer=input("nhập câu trả lời của bạn: ").strip()
            if card.checkanswer(user_answer):
                print("chính xác +1 điểm ")
                score+=1
            else:
                print(f"sai rồi đáp án đúng là {card.answer}")
        print("\n kết quả ktra là: ")
        print(f"số câu trl đúng :{score}/{total} ")
        percent=score*total/100
        print(f"tỉ lệ đạt được là {percent}")
        if percent==100:
            print("xuất sắc b thuộc hết kiến thức")
        elif percent >=50:
            print("khá tốt, hãy cố gắng thêm tí nữa")
        else:
            print("cân ôn tập lại kiếm thức")
def chuongtrinhchinh():
    myquiz=QuizManager("python cho bạn")
    myquiz.add_flashcard("Từ khóa dùng để định nghĩa hàm trong Python là gì?", "def")
    myquiz.add_flashcard("Kiểu dữ liệu nào dùng để lưu trữ danh sách các phần tử có thứ tự?", "list")
    myquiz.add_flashcard("Hàm nào dùng để hiển thị dữ liệu ra màn hình?", "print")
    while True :
        print("\n chương trình ôn tập python")
        print("1.xem danh sách")
        print("2.thêm câu hỏi mới")
        print("3.bắt đàu ktra")
        print("4.thoát chương trình")
        luachon=input("chọn chức năng(1-4): ").strip()
        if luachon=="1":
            myquiz.showdeck()
        elif luachon=="2"   :
            print("\n thêm câu hỏi mới")
            quiz=input ("nhập câu hỏi: ").strip()
            ans= input("nhập trl: ").strip()
            if quiz and ans:
                myquiz.add_flashcard(quiz,ans)

        elif luachon=="3":
            myquiz.startquiz()
        elif luachon=="4"    :
            print("đang thoát chuong trình")
            break
        else:
            print("chọn ko hợp lệ")
chuongtrinhchinh()            
            
        
            
        
                
            
            
            
        
        
        
        
        
        
        
    