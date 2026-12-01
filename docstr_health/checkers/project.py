from collections import Counter
from pathlib import Path
from typing import Generator

from ..checkers.docstring import DocstringChecker
from ..core.exceptions import PythonFilesNotFound, PythonParseError
from ..core.settings import AppSettings
from ..models.module import PythonModule
from ..models.report import ModuleReport, ProjectReport
from ..sources.base import BaseSource


class ProjectChecker:
    def __init__(self, source: BaseSource, settings: AppSettings) -> None:
        self.source: BaseSource = source
        self.settings: AppSettings = settings
        self._python_files = self._scan_python_files()
        self.modules = [PythonModule(file_path=file) for file in self._python_files]
        self._reports: list[ModuleReport] = []
        self._skipped_modules: list[tuple[Path, str]] = []

    @property
    def _target_dir(self):
        return self.source.get_path()

    def get_quantity_of_func_type(self) -> dict:
        counters = [
            Counter(report.get_func_type_quantity()) for report in self._reports
        ]
        total_counter = sum(counters, Counter())
        return dict(total_counter)

    def get_count_modules(self) -> int:
        return len(self._reports)

    def get_statuses_stat(self) -> Counter:
        statuses: list = [report.module_status for report in self._reports]
        return Counter(statuses)

    def get_project_report(self):
        return ProjectReport(statuses=self.get_statuses_stat())

    def docstring_check(
        self,
    ) -> Generator[PythonModule, None, None]:
        for module in self.modules:
            try:
                checker = DocstringChecker(module, settings=self.settings)
                module_report = checker.check_module()
                if module_report is not None:
                    self._reports.append(module_report)
            except PythonParseError as e:
                self._skipped_modules.append((module.file_path, str(e)))

            module.release_tree()
            yield module

    @property
    def skipped_modules(self) -> list[tuple[Path, str]]:
        return self._skipped_modules

    def _is_excluded(self, file_path: Path) -> bool:
        file_name = file_path.name.lower()
        path_str = str(file_path).lower()
        excluded = [word.lower() for word in self.settings.excluded]
        return any(file_name.startswith(excl) or excl in path_str for excl in excluded)

    def _scan_python_files(self) -> list[Path]:
        result: list[Path] = []
        if self.settings.ignore_tests and "test_" not in self.settings.excluded:
            self.settings.excluded.append("test_")

        scan_paths = self.source.get_scan_paths()
        roots = scan_paths if scan_paths is not None else ([self._target_dir] if self._target_dir else [])

        for root in roots:
            if root.is_file():
                if root.suffix == ".py" and not self._is_excluded(root):
                    result.append(root)
                continue

            if not root.is_dir():
                continue

            for file_path in root.rglob("*.py"):
                if not self._is_excluded(file_path):
                    result.append(file_path)

        if not result:
            raise PythonFilesNotFound()

        return result
