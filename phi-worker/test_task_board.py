from task_board import task_values


def test_task_board_values_do_not_include_mail_content():
    record = {"id": "work-1", "task": "접촉·상담", "status": "DRAFT", "result": {"recommendation": {"next_action": "예산을 확인"}}, "input": "private email body"}
    assert task_values(record) == ("work-1", "접촉·상담", "DRAFT", "", "", "예산을 확인")
