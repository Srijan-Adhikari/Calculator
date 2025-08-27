import tkinter as tk

class Calculator:
    def __init__(self):
        self.root=tk.Tk()
        
        self.root.geometry('500x500')

        self.textbar=tk.Text(self.root,height=2,font=('Arial',18))
        self.textbar.pack(padx=5,pady=5)
 
#    --------------------------------button-----------------------------------------------------------------------
        self.buttonframe=tk.Frame(self.root)
        self.buttonframe.columnconfigure(0,weight=1)
        self.buttonframe.columnconfigure(1,weight=1)
        self.buttonframe.columnconfigure(2,weight=1)
        self.buttonframe.columnconfigure(3,weight=1)
        
        self.btn1=tk.Button(self.buttonframe,text='1',font=('Arial',18), command=lambda:self.button_click('1'))
        self.btn1.grid(row=0,column=0,sticky=tk.W+tk.E)
        self.btn2=tk.Button(self.buttonframe,text='2',font=('Arial',18), command=lambda:self.button_click('2'))
        self.btn2.grid(row=0,column=1,sticky=tk.W+tk.E)
        self.btn3=tk.Button(self.buttonframe,text='3',font=('Arial',18), command=lambda:self.button_click('3'))
        self.btn3.grid(row=0,column=2,sticky=tk.W+tk.E)
        self.btn4=tk.Button(self.buttonframe,text='4',font=('Arial',18), command=lambda:self.button_click('4'))
        self.btn4.grid(row=1,column=0,sticky=tk.W+tk.E)
        self.btn5=tk.Button(self.buttonframe,text='5',font=('Arial',18), command=lambda:self.button_click('5'))
        self.btn5.grid(row=1,column=1,sticky=tk.W+tk.E)
        self.btn6=tk.Button(self.buttonframe,text='6',font=('Arial',18), command=lambda:self.button_click('6'))
        self.btn6.grid(row=1,column=2,sticky=tk.W+tk.E)
        self.btn7=tk.Button(self.buttonframe,text='7',font=('Arial',18), command=lambda:self.button_click('7'))
        self.btn7.grid(row=2,column=0,sticky=tk.W+tk.E)
        self.btn8=tk.Button(self.buttonframe,text='8',font=('Arial',18), command=lambda:self.button_click('8'))
        self.btn8.grid(row=2,column=1,sticky=tk.W+tk.E)
        self.btn9=tk.Button(self.buttonframe,text='9',font=('Arial',18), command=lambda:self.button_click('9'))
        self.btn9.grid(row=2,column=2,sticky=tk.W+tk.E)
        self.btn10=tk.Button(self.buttonframe,text='.',font=('Arial',18), command=lambda:self.button_click('.'))
        self.btn10.grid(row=3,column=0,sticky=tk.W+tk.E)
        self.btn11=tk.Button(self.buttonframe,text='0',font=('Arial',18), command=lambda:self.button_click('0'))
        self.btn11.grid(row=3,column=1,sticky=tk.W+tk.E)
        self.btn12=tk.Button(self.buttonframe,text='=',font=('Arial',18), command=self.operator)
        self.btn12.grid(row=3,column=2,sticky=tk.W+tk.E)
        self.btn13=tk.Button(self.buttonframe,text='+',font=('Arial',18), command=lambda:self.button_click('+'))
        self.btn13.grid(row=0,column=3,sticky=tk.W+tk.E)
        self.btn14=tk.Button(self.buttonframe,text='-',font=('Arial',18), command=lambda:self.button_click('-'))
        self.btn14.grid(row=1,column=3,sticky=tk.W+tk.E)
        self.btn15=tk.Button(self.buttonframe,text='*',font=('Arial',18), command=lambda:self.button_click('*'))
        self.btn15.grid(row=2,column=3,sticky=tk.W+tk.E)
        self.btn16=tk.Button(self.buttonframe,text='/',font=('Arial',18), command=lambda:self.button_click('/'))
        self.btn16.grid(row=3,column=3,sticky=tk.W+tk.E)
        self.btn17=tk.Button(self.buttonframe,text='%',font=('Arial',18), command=lambda:self.button_click('%'))
        self.btn17.grid(row=4,column=3,sticky=tk.W+tk.E)
        self.btn18=tk.Button(self.buttonframe,text='(',font=('Arial',18), command=lambda:self.button_click('('))
        self.btn18.grid(row=4,column=0,sticky=tk.W+tk.E)
        self.btn19=tk.Button(self.buttonframe,text='AC',font=('Arial',18), command=self.clear)
        self.btn19.grid(row=4,column=1,sticky=tk.W+tk.E)
        self.btn20=tk.Button(self.buttonframe,text=')',font=('Arial',18), command=lambda:self.button_click(')'))
        self.btn20.grid(row=4,column=2,sticky=tk.W+tk.E)
# -------------------butto-end----------------------------------------------------------------------------------






        self.buttonframe.pack(fill='x')

        self.root.mainloop()


    def button_click(self,value):
        self.textbar.insert(tk.END,value)

    def clear(self):
        self.textbar.delete('1.0',tk.END)

    def operator(self):
        expression=self.textbar.get('1.0',tk.END).strip()
        try:
            result=eval(expression)
            self.clear()
            self.textbar.insert(tk.END,str(result))
        except Exception:
            self.clear()
            self.textbar.insert('1.0','Error')


Calculator()