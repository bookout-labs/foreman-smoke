import os


def test_throwaway_pr_cannot_merge():
    assert os.environ.get("GITHUB_EVENT_NAME") != "merge_group", "Throwaway arm proof must stay unmerged"
