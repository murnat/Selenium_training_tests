import sys
import time
import unittest
from datetime import datetime
from pathlib import Path


class TimedTextTestResult(unittest.TextTestResult):
    def startTest(self, test):
        self._start_time = time.time()
        self._start_dt = datetime.now()

        # Якщо verbosity=2 (showAll=True), додаємо таймстемп перед назвою тесту
        if self.showAll:
            self.stream.write(f"[{self._start_dt.strftime('%Y-%m-%d %H:%M:%S')}] ")

        super().startTest(test)

    def stopTest(self, test):
        super().stopTest(test)
        elapsed = time.time() - self._start_time
        finished_at = datetime.now().strftime("%H:%M:%S")
        self.stream.writeln(
            f"       -> Finished at: {finished_at} | Execution time: {elapsed:.2f}s"
        )


# Щоб запустити всі тести в папці tests вводимо в терміналі python run_tests.py,
# щоб запустити якийсь окремий тест - python run_tests.py test_login.py
if __name__ == "__main__":
    current_file = Path(__file__).resolve()
    tests_dir = current_file.parent / "tests"
    report_path = current_file.parent / "tests" / f"{current_file.stem}_results.txt"

    # sys.argv[0] -- це завжди назва самого скрипта ('run_tests.py')
    # sys.argv[1] -- перший аргумент, переданий після назви скрипта в терміналі
    if len(sys.argv) > 1:
        target = sys.argv[1]
        if target.endswith(".py"):
            # Якщо передали назву файлу, шукаємо тільки його
            suite = unittest.defaultTestLoader.discover(
                start_dir=str(tests_dir), pattern=Path(target).name
            )
        else:
            # Якщо передали шлях через крапку до класу чи конкретного тесту
            # example: python run_tests.py tests.test_login.LoginTest.test_wrong_password
            suite = unittest.defaultTestLoader.loadTestsFromName(target)
    else:
        # Якщо аргументів немає -- запускаємо всі тести в папці 'tests'
        suite = unittest.defaultTestLoader.discover(start_dir=str(tests_dir))

    with open(report_path, "w", encoding="utf-8") as f:
        # Записуємо час початку прогону в шапку звіту
        run_start = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        f.write(f"==================================================\n")
        f.write(f"TEST RUN STARTED: {run_start}\n")
        f.write(f"==================================================\n\n")

        runner = unittest.TextTestRunner(
            stream=f, verbosity=2, resultclass=TimedTextTestResult
        )
        runner.run(suite)

        # Записуємо час завершення в підвал звіту
        run_end = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        f.write(f"\n==================================================\n")
        f.write(f"TEST RUN FINISHED: {run_end}\n")
        f.write(f"==================================================\n")