import unittest
import os
from task_manager import TaskManager

class TestTaskManagerBugProof(unittest.TestCase):

    def setUp(self):
        self.manager = TaskManager()

    def tearDown(self):
        if os.path.exists("tasks.dat"):
            os.remove("tasks.dat")

    # ========================================================
    # PROOF 1: EMPTY TITLE VALIDATION BUG (Yeh Test FAIL Hoga)
    # ========================================================
    def test_proof_empty_title_should_not_be_allowed(self):
        """TC_BUG_01: Agar title empty ho, toh task list mein add nahi hona chahiye"""
        # Hum empty title ke sath task add karne ki koshish kar rahe hain
        self.manager.add_task("", "High", "20-05-2026")
        
        # EXPECTATION: Task list khali (0) honi chahiye kyunki input invalid hai
        # ACTUAL: Kyunki code mein check nahi hai, task add ho jayega (len 1 ho jayegi) aur test FAIL ho jayega!
        self.assertEqual(len(self.manager.tasks), 0, "BUG FOUND: System allowed an empty task title to be added!")


    # ========================================================
    # PROOF 2: INVALID PRIORITY BUG (Yeh Test FAIL Hoga)
    # ========================================================
    def test_proof_invalid_priority_should_be_rejected(self):
        """TC_BUG_02: Agar priority 'High/Medium/Low' ke elawa kuch aur ho to reject honi chahiye"""
        # Hum galat priority 'ABCXYZ' ke sath task add kar rahe hain
        self.manager.add_task("Test Priority Bug", "ABCXYZ", "20-05-2026")
        
        # EXPECTATION: Invalid priority accept nahi honi chahiye (List status should be 0)
        # ACTUAL: Code priority check nahi karta, isiliye 'ABCXYZ' accept ho jayega aur test FAIL ho jayega!
        self.assertEqual(len(self.manager.tasks), 0, "BUG FOUND: System accepted an invalid priority value!")

if __name__ == '__main__':
    unittest.main()