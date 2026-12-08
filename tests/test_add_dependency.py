import tomllib

from yapping.commands import add_dependency
from yapping.commands import add_optional_dependency


def test_add_dependency_adds_dependency(setup_file):
    add_dependency(setup_file, "foo", "bar")

    with open(setup_file, "rb") as fp:
        data = tomllib.load(fp)

    assert "foo" in data["project"]["dependencies"]


def test_add_dependency_adds_dependency_are_sorted(setup_file):
    add_dependency(setup_file, "foo", "bar")

    with open(setup_file, "rb") as fp:
        data = tomllib.load(fp)

    assert data["project"]["dependencies"] == [
        "bar",
        "django",
        "djangorestframework",
        "foo",
        "pip-tools",
        "tomli-w",
    ]


def test_add_dependency_is_idempotent(setup_file):
    add_dependency(setup_file, "bar")
    add_dependency(setup_file, "bar")

    with open(setup_file, "rb") as fp:
        data = tomllib.load(fp)

    assert data["project"]["dependencies"].count("bar") == 1


def test_add_optional_dependency_adds_dependency_to_optional_dependencies(setup_file):
    add_optional_dependency(setup_file, "test", "foo")

    with open(setup_file, "rb") as fp:
        data = tomllib.load(fp)

    assert "foo" in data["project"]["optional-dependencies"]["test"]


def test_add_optional_dependency_adds_dependency_to_extra_set(setup_file):
    extra = "docs"
    add_optional_dependency(setup_file, extra, "foo")

    with open(setup_file, "rb") as fp:
        data = tomllib.load(fp)

    assert "foo" in data["project"]["optional-dependencies"][extra]


def test_add_optional_dependency_adds_dependency_to_optional_dependencies_are_sorted(
    setup_file,
):
    add_optional_dependency(setup_file, "test", "foo")

    with open(setup_file, "rb") as fp:
        data = tomllib.load(fp)

    assert data["project"]["optional-dependencies"]["test"] == [
        "covdefaults",
        "foo",
        "pytest",
        "pytest-cov",
        "pytest-randomly",
        "pytest-xdist",
        "time-machine",
    ]


def test_add_optional_dependency_is_idempotent(setup_file):
    add_optional_dependency(setup_file, "test", "foo")
    add_optional_dependency(setup_file, "test", "foo")

    with open(setup_file, "rb") as fp:
        data = tomllib.load(fp)

    assert data["project"]["optional-dependencies"]["test"].count("foo") == 1
