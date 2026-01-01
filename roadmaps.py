def generate_roadmap(major, level, goal):
    roadmap = f"""
🎓 **خارطة طريق لتخصص {major}**
📊 المستوى: {level}
🎯 الهدف: {goal}

━━━━━━━━━━━━━━━
🔹 **1. الأساسيات**
- الرياضيات والمنطق
- مهارات التفكير التحليلي
- أساسيات الحاسوب

━━━━━━━━━━━━━━━
🔹 **2. المواد الأساسية**
"""

    if major == "Computer Science":
        roadmap += """
- Programming (Python / Java)
- Data Structures
- Algorithms
- Databases
"""
    elif major == "CCE":
        roadmap += """
- Circuit Analysis
- Digital Logic
- Signals & Systems
- Networking Basics
"""
    elif major == "Software Engineering":
        roadmap += """
- Software Design
- OOP
- Testing
- Software Architecture
"""
    elif major == "Electrical Engineering":
        roadmap += """
- Circuits
- Electronics
- Control Systems
- Power Systems
"""
    elif major == "Business Administration":
        roadmap += """
- Management
- Accounting
- Marketing
- Economics
"""

    roadmap += """
━━━━━━━━━━━━━━━
🔹 **3. المهارات العملية**
- حل مسائل
- مشاريع تطبيقية
- العمل الجماعي

━━━━━━━━━━━━━━━
🔹 **4. الأدوات والتقنيات**
- Git & GitHub
- Office / VS Code
- أدوات تخصصك

━━━━━━━━━━━━━━━
🔹 **5. خطة أسبوعية مقترحة**
- 2 أيام دراسة نظرية
- 2 أيام تطبيق
- 1 يوم مراجعة
- 1 يوم تطوير مهارة
"""

    return roadmap
