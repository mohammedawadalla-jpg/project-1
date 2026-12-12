# -*- coding: utf-8 -*-
"""
Created on Sat Dec 12 17:44:50 2026

@author: nourm
"""

# -*- coding: utf-8 -*-
"""
Created on Sat Dec 12 2026
@author: nourm
"""

from datetime import datetime

# ============================================================
# SCRIPT HEADER: Execution Audit Trail
# ============================================================
student_name = "HASHEM MOHAMMED AWADALLA NOUR EDDIN"
matric_no = "A26KM4019"

print("=" * 60)
print(f"OPERATOR NAME : {student_name}")
print(f"MATRIC NUMBER : {matric_no}")
print(f"START TIME (ISO): {datetime.now().isoformat()}")
print("=" * 60)

# --- STUDENT TASKS WILL BE PLACED HERE ---
for minutes in range(60):
    for seconds in range(0, 60):
        print(f"{minutes}: {seconds:02d}")

# ============================================================
# SCRIPT TRAILER: Completion Timestamp
# ============================================================
print("=" * 60)
print(f"COMPLETION TIME (ISO): {datetime.now().isoformat()}")
print("=" * 60)