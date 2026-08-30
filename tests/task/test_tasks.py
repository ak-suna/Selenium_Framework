import pytest
from pages.task.tasks_list_page import TasksListPage
from pages.task.task_form_page import TaskFormPage
from pages.task.task_detail_page import TaskDetailPage

TASK_TITLE = "Automated test task"
TASK_TITLE_EDITED = "Automated test task (edited)"
FUTURE_TASK_TITLE = "Automated future task"


@pytest.fixture
def tasks_page(authenticated_driver):
    page = TasksListPage(authenticated_driver)
    page.open()
    return page


def test_tasks_page_loads(tasks_page):
    assert tasks_page.is_element_visible(tasks_page.PAGE_HEADER)


def test_create_new_task(tasks_page):
    tasks_page.click_new_task()

    form = TaskFormPage(tasks_page.driver)
    form.fill_basic_details(
        title=TASK_TITLE,
        description="Created via Selenium",
        task_type="General",
        status="Open",
    )
    form.set_priority("High")
    form.assign_to("Anil Poudyal")
    form.set_due_today()
    form.set_due_time("14:30")
    form.create_task()

    assert tasks_page.is_task_visible(TASK_TITLE)


def test_create_task_with_future_due_date(tasks_page):
    """Covers the 'Tomorrow' quick-date path, verified under the Upcoming tab.
    NOTE: the due date field opens a custom Nepali (BS) calendar widget on click/type —
    typing an arbitrary date directly is unreliable, so we stick to the quick-select buttons."""
    tasks_page.click_new_task()

    form = TaskFormPage(tasks_page.driver)
    form.fill_basic_details(title=FUTURE_TASK_TITLE, task_type="General", status="Open")
    form.set_priority("Low")
    form.set_due_tomorrow()
    form.create_task()

    tasks_page.go_to_tab(tasks_page.TAB_UPCOMING)
    assert tasks_page.is_task_visible(FUTURE_TASK_TITLE)

    tasks_page.delete_task_from_list(FUTURE_TASK_TITLE)
    tasks_page.confirm_delete()
    tasks_page.wait_until_task_removed(FUTURE_TASK_TITLE)


def test_edit_task_from_list(tasks_page):
    tasks_page.edit_task_from_list(TASK_TITLE)

    form = TaskFormPage(tasks_page.driver)
    form.fill_basic_details(title=TASK_TITLE_EDITED)
    form.set_priority("Urgent")
    form.save_changes()

    assert tasks_page.is_task_visible(TASK_TITLE_EDITED)


def test_open_task_and_add_comment(tasks_page):
    tasks_page.open_task(TASK_TITLE_EDITED)

    detail = TaskDetailPage(tasks_page.driver)
    detail.add_comment("Checked in via automation")
    detail.close()


def test_mark_task_complete(tasks_page):
    tasks_page.mark_task_complete(TASK_TITLE_EDITED)


def test_filter_by_priority(tasks_page):
    tasks_page.filter_by_priority("Urgent")
    assert tasks_page.is_task_visible(TASK_TITLE_EDITED)


def test_filter_by_task_type(tasks_page):
    tasks_page.filter_by_task_type("General")


def test_search_tasks(tasks_page):
    tasks_page.search("Automated")
    assert tasks_page.is_task_visible(TASK_TITLE_EDITED)


def test_refresh_page(tasks_page):
    tasks_page.refresh()
    assert tasks_page.is_element_visible(tasks_page.PAGE_HEADER)


def test_delete_task(tasks_page):
    tasks_page.delete_task_from_list(TASK_TITLE_EDITED)
    tasks_page.confirm_delete()
    assert tasks_page.wait_until_task_removed(TASK_TITLE_EDITED)