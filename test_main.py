from main import add_task, complete_task, completion_rate, list_tasks


def test_add_task():
    tasks = []
    task = add_task(tasks, "테스트 업무")
    assert task["title"] == "테스트 업무"
    assert task["done"] is False
    assert len(tasks) == 1


def test_complete_task():
    tasks = []
    add_task(tasks, "완료할 업무")
    result = complete_task(tasks, "완료할 업무")
    assert result is True
    assert tasks[0]["done"] is True


def test_complete_task_not_found():
    tasks = []
    result = complete_task(tasks, "없는 업무")
    assert result is False


def test_completion_rate_empty():
    # 업무가 없을 때 0.0을 반환해야 함
    assert completion_rate([]) == 0.0


def test_completion_rate_mixed():
    tasks = []
    add_task(tasks, "업무1")
    add_task(tasks, "업무2")
    complete_task(tasks, "업무1")
    assert completion_rate(tasks) == 50.0


def test_list_tasks_only_pending():
    tasks = []
    add_task(tasks, "업무A")
    add_task(tasks, "업무B")
    complete_task(tasks, "업무A")
    pending = list_tasks(tasks, only_pending=True)
    assert len(pending) == 1
    assert pending[0]["title"] == "업무B"
