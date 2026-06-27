class Tasks:
    def __init__(self,task_id = None,task_title = None,task_status = None,tasks = None):
        self.task_id = task_id
        self.task_title = task_title
        self.task_status = task_status
        if tasks == None:
            self.tasks = []
        else:
            self.tasks = tasks

    def __str__(self):
        return f"{self.task_id} | {self.task_title} | {self.task_status}"

    def add_task(self):
        if not self.tasks :
            task_id = 1
        else:
            task_id = max(task.task_id for task in self.tasks) + 1
        task_title = input("Enter task title : ")
        task_status = "Pending"
        new_task = Tasks(task_id,task_title,task_status)
        self.tasks.append(new_task)
        self.save()

    def view_tasks(self):
        for tasks in self.tasks:
            print(f"[{tasks.task_id}] {tasks.task_title} - {tasks.task_status}")
    
    def mark_done(self):
        task_id = int(input("Enter task id to mark it as done : "))
        for task in self.tasks:
            if task.task_id == task_id:
                task.task_status = "Done"
                print("Task status updated!!")
                self.save()  
                break  
        else:
            raise ValueError
            

    def delete_task(self):
        task_id = int(input("Enter task id you want to remove : "))
        for task in self.tasks:
            if task.task_id == task_id:
                self.tasks.remove(task)
                print("Task Deleted!!!")
                self.save()
                break
        else:
            raise ValueError
        
    def save(self):
        with open("todo.txt","w") as f:
            for task in self.tasks:
                f.write(str(task) + "\n")
    
    def load(self):
        try:
            with open("todo.txt","r") as f:
                for line in f:
                    line = line.strip()
                    parts = line.split("|")
                    task_id = int(parts[0].strip())
                    task_title = parts[1].strip()
                    task_status = parts[2].strip()
                    new_task = Tasks(task_id,task_title,task_status)
                    self.tasks.append(new_task)
        except FileNotFoundError:
            pass

t1 = Tasks()
t1.load()
try:
    while True:
        op = input("Enter operation to perform(add,view,mark,delete) : ")
        if op == "add":
            t1.add_task()
        if op == "view":
            t1.view_tasks()
        if op == "mark":
            t1.mark_done()
        if op == "delete":
            t1.delete_task()
        if input("continue ? (y/n) ") != "y":
            break
except ValueError:
    print("Enter Valid Value!!!")