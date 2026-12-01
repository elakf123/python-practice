from task import Task
from todo_oop import mark_task_done, remove_task


def test_mark_task_done_valid_number():
    tasks = [Task("a"), Task("b")]
    result = mark_task_done(tasks, 2)
    assert result == True
    assert tasks[1].done == True 
    assert tasks[0].done == False

def test_mark_task_done_number_too_big():
    tasks = [Task("a"), Task("b")]
    result = mark_task_done(tasks, 5)
    assert result == False
    assert tasks[1].done == False
    assert tasks[0].done == False


def test_mark_task_done_zero():
    tasks = [Task("a"), Task("b")]
    result = mark_task_done(tasks, 0)
    assert result == False
    assert tasks[1].done == False
    assert tasks[0].done == False

def test_remove_task_valid_number():
    tasks = [Task("a"), Task("b")]
    result = remove_task(tasks, 1)
    assert result == True
    assert len(tasks) == 1
    assert tasks[0].title == "b"

def test_remove_task_invalid_number():
    tasks = [Task("a"), Task("b")]
    result = remove_task(tasks, 10)
    assert result == False
    assert len(tasks) == 2
    assert tasks[0].title == "a"
    assert tasks[1].title == "b"
    
