from datetime import date


def add_task(tasks: list[dict], title: str) -> dict:
    task = {"title": title, "done": False, "date": str(date.today())}
    tasks.append(task)
    return task


def complete_task(tasks: list[dict], title: str) -> bool:
    for task in tasks:
        if task["title"] == title:
            task["done"] = True
            return True
    return False


def completion_rate(tasks: list[dict]) -> float:
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t["done"])
    return done / len(tasks) * 100


def list_tasks(tasks: list[dict], only_pending: bool = False) -> list[dict]:
    if only_pending:
        return [t for t in tasks if not t["done"]]
    return tasks


if __name__ == "__main__":
    tasks: list[dict] = []

    add_task(tasks, "아침 회의 준비")
    add_task(tasks, "부품 재고 확인")
    add_task(tasks, "설비 점검 보고서 작성")

    complete_task(tasks, "아침 회의 준비")

    print(f"전체 업무: {len(tasks)}건")
    print(f"완료율: {completion_rate(tasks):.1f}%")
    print("\n미완료 업무:")
    for t in list_tasks(tasks, only_pending=True):
        print(f"  - {t['title']}")
