// Application Data
let appData = {
    students: [
        {id: 1, name: "John Doe", email: "john.doe@student.edu", class: "10", section: "A", phone: "9876543210", rollNo: "2024001"},
        {id: 2, name: "Jane Smith", email: "jane.smith@student.edu", class: "10", section: "A", phone: "9876543211", rollNo: "2024002"},
        {id: 3, name: "Mike Johnson", email: "mike.j@student.edu", class: "10", section: "B", phone: "9876543212", rollNo: "2024003"},
        {id: 4, name: "Sarah Wilson", email: "sarah.w@student.edu", class: "11", section: "A", phone: "9876543213", rollNo: "2024004"},
        {id: 5, name: "David Brown", email: "david.b@student.edu", class: "11", section: "B", phone: "9876543214", rollNo: "2024005"}
    ],
    teachers: [
        {id: 1, name: "Dr. Robert Anderson", email: "r.anderson@school.edu", subject: "Mathematics", classes: ["10A", "11A"], phone: "9876543220"},
        {id: 2, name: "Ms. Lisa Parker", email: "l.parker@school.edu", subject: "English", classes: ["10A", "10B"], phone: "9876543221"},
        {id: 3, name: "Mr. James Wilson", email: "j.wilson@school.edu", subject: "Science", classes: ["11A", "11B"], phone: "9876543222"}
    ],
    classes: [
        {id: 1, name: "10", section: "A", teacher: "Dr. Robert Anderson", subject: "Mathematics", students: 25},
        {id: 2, name: "10", section: "B", teacher: "Ms. Lisa Parker", subject: "English", students: 28},
        {id: 3, name: "11", section: "A", teacher: "Dr. Robert Anderson", subject: "Mathematics", students: 22},
        {id: 4, name: "11", section: "B", teacher: "Mr. James Wilson", subject: "Science", students: 26}
    ],
    attendance: [
        {studentId: 1, date: "2024-08-19", status: "Present", subject: "Mathematics", class: "10A"},
        {studentId: 2, date: "2024-08-19", status: "Present", subject: "Mathematics", class: "10A"},
        {studentId: 3, date: "2024-08-19", status: "Absent", subject: "English", class: "10B"},
        {studentId: 1, date: "2024-08-18", status: "Present", subject: "Mathematics", class: "10A"},
        {studentId: 2, date: "2024-08-18", status: "Absent", subject: "Mathematics", class: "10A"},
        {studentId: 4, date: "2024-08-19", status: "Present", subject: "Mathematics", class: "11A"},
        {studentId: 5, date: "2024-08-19", status: "Present", subject: "Science", class: "11B"}
    ],
    subjects: [
        {id: 1, name: "Mathematics", code: "MATH101", teacher: "Dr. Robert Anderson"},
        {id: 2, name: "English", code: "ENG101", teacher: "Ms. Lisa Parker"},
        {id: 3, name: "Science", code: "SCI101", teacher: "Mr. James Wilson"}
    ],
    users: [
        {username: "admin", password: "admin123", role: "admin", name: "System Administrator"},
        {username: "teacher1", password: "teacher123", role: "teacher", name: "Dr. Robert Anderson", teacherId: 1},
        {username: "student1", password: "student123", role: "student", name: "John Doe", studentId: 1}
    ]
};

// Current user state
let currentUser = null;
let currentView = 'dashboard';

// Navigation configurations for different roles
const navigationConfig = {
    admin: [
        {id: 'dashboard', label: 'Dashboard', view: 'adminDashboard'},
        {id: 'students', label: 'Students', view: 'studentsView'},
        {id: 'teachers', label: 'Teachers', view: 'teachersView'},
        {id: 'classes', label: 'Classes', view: 'classesView'},
        {id: 'attendance', label: 'Attendance', view: 'attendanceView'},
        {id: 'reports', label: 'Reports', view: 'reportsView'}
    ],
    teacher: [
        {id: 'dashboard', label: 'Dashboard', view: 'teacherDashboard'},
        {id: 'classes', label: 'My Classes', view: 'teacherClassesView'},
        {id: 'takeAttendance', label: 'Take Attendance', view: 'takeAttendanceView'},
        {id: 'viewAttendance', label: 'View Attendance', view: 'teacherAttendanceView'}
    ],
    student: [
        {id: 'dashboard', label: 'Dashboard', view: 'studentDashboard'},
        {id: 'attendance', label: 'My Attendance', view: 'studentAttendanceView'},
        {id: 'profile', label: 'Profile', view: 'studentProfileView'}
    ]
};

// Initialize the application
document.addEventListener('DOMContentLoaded', function() {
    initializeApp();
    setupEventListeners();
    loadStoredData();
});

function initializeApp() {
    // Ensure login page is shown initially
    showLoginPage();
    
    // Set today's date for attendance
    const today = new Date().toISOString().split('T')[0];
    const dateInputs = document.querySelectorAll('input[type="date"]');
    dateInputs.forEach(input => {
        if (input.id === 'attendanceDate') {
            input.value = today;
        }
    });
}

function showLoginPage() {
    const loginPage = document.getElementById('loginPage');
    const mainApp = document.getElementById('mainApp');
    
    if (loginPage && mainApp) {
        loginPage.style.display = 'flex';
        mainApp.style.display = 'none';
    }
}

function setupEventListeners() {
    // Login form
    const loginForm = document.getElementById('loginForm');
    if (loginForm) {
        loginForm.addEventListener('submit', handleLogin);
    }
    
    // Logout button
    const logoutBtn = document.getElementById('logoutBtn');
    if (logoutBtn) {
        logoutBtn.addEventListener('click', handleLogout);
    }
    
    // Add Student Modal
    const addStudentBtn = document.getElementById('addStudentBtn');
    if (addStudentBtn) {
        addStudentBtn.addEventListener('click', () => {
            const modal = document.getElementById('addStudentModal');
            if (modal) {
                modal.classList.remove('hidden');
            }
        });
    }
    
    // Modal close buttons
    document.querySelectorAll('.modal-close').forEach(btn => {
        btn.addEventListener('click', closeModals);
    });
    
    // Add student form
    const addStudentForm = document.getElementById('addStudentForm');
    if (addStudentForm) {
        addStudentForm.addEventListener('submit', handleAddStudent);
    }
    
    // Attendance controls
    const loadStudentsBtn = document.getElementById('loadStudentsBtn');
    if (loadStudentsBtn) {
        loadStudentsBtn.addEventListener('click', loadStudentsForAttendance);
    }
    
    const saveAttendanceBtn = document.getElementById('saveAttendanceBtn');
    if (saveAttendanceBtn) {
        saveAttendanceBtn.addEventListener('click', saveAttendance);
    }
    
    // Filter controls
    const filterBtn = document.getElementById('filterBtn');
    if (filterBtn) {
        filterBtn.addEventListener('click', filterAttendance);
    }
    
    // Close modals when clicking outside
    document.querySelectorAll('.modal').forEach(modal => {
        modal.addEventListener('click', (e) => {
            if (e.target === modal) {
                closeModals();
            }
        });
    });
}

function loadStoredData() {
    const stored = localStorage.getItem('attendanceSystemData');
    if (stored) {
        try {
            appData = JSON.parse(stored);
        } catch (e) {
            console.error('Error loading stored data:', e);
            saveToStorage();
        }
    } else {
        saveToStorage();
    }
}

function saveToStorage() {
    try {
        localStorage.setItem('attendanceSystemData', JSON.stringify(appData));
    } catch (e) {
        console.error('Error saving data:', e);
    }
}

function handleLogin(e) {
    e.preventDefault();
    
    const username = document.getElementById('username').value.trim();
    const password = document.getElementById('password').value.trim();
    const userType = document.getElementById('userType').value;
    
    if (!username || !password || !userType) {
        alert('Please fill in all fields');
        return;
    }
    
    const user = appData.users.find(u => 
        u.username === username && 
        u.password === password && 
        u.role === userType
    );
    
    if (user) {
        currentUser = user;
        showMainApp();
        setupNavigation();
        showDashboard();
    } else {
        alert('Invalid credentials. Please check your username, password, and user type.');
    }
}

function handleLogout() {
    currentUser = null;
    showLoginPage();
    
    // Reset form
    const loginForm = document.getElementById('loginForm');
    if (loginForm) {
        loginForm.reset();
    }
}

function showMainApp() {
    const loginPage = document.getElementById('loginPage');
    const mainApp = document.getElementById('mainApp');
    
    if (loginPage && mainApp) {
        loginPage.style.display = 'none';
        mainApp.style.display = 'grid';
    }
    
    // Update header
    const userInfo = document.getElementById('userInfo');
    if (userInfo && currentUser) {
        userInfo.textContent = `Welcome, ${currentUser.name}`;
    }
}

function setupNavigation() {
    if (!currentUser || !currentUser.role) return;
    
    const nav = navigationConfig[currentUser.role];
    const sidebar = document.getElementById('sidebarNav');
    
    if (!sidebar || !nav) return;
    
    sidebar.innerHTML = '';
    
    nav.forEach(item => {
        const navItem = document.createElement('button');
        navItem.className = 'nav-item';
        navItem.textContent = item.label;
        navItem.dataset.view = item.view;
        navItem.dataset.id = item.id;
        
        if (item.id === 'dashboard') {
            navItem.classList.add('active');
        }
        
        navItem.addEventListener('click', () => {
            switchView(item.view, item.id, item.label);
        });
        
        sidebar.appendChild(navItem);
    });
}

function switchView(viewId, navId, title) {
    // Hide all views
    document.querySelectorAll('.dashboard-view, .management-view').forEach(view => {
        view.classList.add('hidden');
    });
    
    // Show selected view
    const targetView = document.getElementById(viewId);
    if (targetView) {
        targetView.classList.remove('hidden');
    }
    
    // Update navigation
    document.querySelectorAll('.nav-item').forEach(item => {
        item.classList.remove('active');
    });
    
    const activeNav = document.querySelector(`[data-id="${navId}"]`);
    if (activeNav) {
        activeNav.classList.add('active');
    }
    
    // Update header
    const headerTitle = document.getElementById('headerTitle');
    if (headerTitle) {
        headerTitle.textContent = title;
    }
    
    // Load view-specific data
    setTimeout(() => {
        switch (viewId) {
            case 'adminDashboard':
                loadAdminDashboard();
                break;
            case 'studentsView':
                loadStudentsView();
                break;
            case 'teachersView':
                loadTeachersView();
                break;
            case 'attendanceView':
                loadAttendanceView();
                break;
            case 'teacherDashboard':
                loadTeacherDashboard();
                break;
            case 'takeAttendanceView':
                loadTakeAttendanceView();
                break;
            case 'studentDashboard':
                loadStudentDashboard();
                break;
        }
    }, 100);
}

function showDashboard() {
    if (!currentUser) return;
    
    switch (currentUser.role) {
        case 'admin':
            switchView('adminDashboard', 'dashboard', 'Admin Dashboard');
            break;
        case 'teacher':
            switchView('teacherDashboard', 'dashboard', 'Teacher Dashboard');
            break;
        case 'student':
            switchView('studentDashboard', 'dashboard', 'Student Dashboard');
            break;
    }
}

function loadAdminDashboard() {
    // Update stats
    const totalStudentsEl = document.getElementById('totalStudents');
    const totalTeachersEl = document.getElementById('totalTeachers');
    const totalClassesEl = document.getElementById('totalClasses');
    const todayAttendanceEl = document.getElementById('todayAttendance');
    
    if (totalStudentsEl) totalStudentsEl.textContent = appData.students.length;
    if (totalTeachersEl) totalTeachersEl.textContent = appData.teachers.length;
    if (totalClassesEl) totalClassesEl.textContent = appData.classes.length;
    
    // Calculate today's attendance
    const today = new Date().toISOString().split('T')[0];
    const todayAttendance = appData.attendance.filter(a => a.date === today);
    const presentToday = todayAttendance.filter(a => a.status === 'Present').length;
    const attendancePercentage = todayAttendance.length > 0 ? 
        Math.round((presentToday / todayAttendance.length) * 100) : 0;
    
    if (todayAttendanceEl) todayAttendanceEl.textContent = `${attendancePercentage}%`;
    
    // Create attendance chart
    setTimeout(() => {
        createAttendanceChart();
    }, 200);
}

function createAttendanceChart() {
    const canvas = document.getElementById('attendanceChart');
    if (!canvas) return;
    
    const ctx = canvas.getContext('2d');
    
    // Clear any existing chart
    if (window.attendanceChartInstance) {
        window.attendanceChartInstance.destroy();
    }
    
    // Get last 7 days attendance data
    const last7Days = [];
    const presentCounts = [];
    const absentCounts = [];
    
    for (let i = 6; i >= 0; i--) {
        const date = new Date();
        date.setDate(date.getDate() - i);
        const dateStr = date.toISOString().split('T')[0];
        
        const dayAttendance = appData.attendance.filter(a => a.date === dateStr);
        const present = dayAttendance.filter(a => a.status === 'Present').length;
        const absent = dayAttendance.filter(a => a.status === 'Absent').length;
        
        last7Days.push(date.toLocaleDateString('en-US', { weekday: 'short' }));
        presentCounts.push(present);
        absentCounts.push(absent);
    }
    
    window.attendanceChartInstance = new Chart(ctx, {
        type: 'bar',
        data: {
            labels: last7Days,
            datasets: [{
                label: 'Present',
                data: presentCounts,
                backgroundColor: '#1FB8CD',
                borderColor: '#1FB8CD',
                borderWidth: 1
            }, {
                label: 'Absent',
                data: absentCounts,
                backgroundColor: '#B4413C',
                borderColor: '#B4413C',
                borderWidth: 1
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            scales: {
                y: {
                    beginAtZero: true,
                    ticks: {
                        stepSize: 1
                    }
                }
            },
            plugins: {
                legend: {
                    position: 'top'
                }
            }
        }
    });
}

function loadStudentsView() {
    const tbody = document.getElementById('studentsTableBody');
    if (!tbody) return;
    
    tbody.innerHTML = '';
    
    appData.students.forEach(student => {
        const row = document.createElement('tr');
        row.innerHTML = `
            <td>${student.rollNo}</td>
            <td>${student.name}</td>
            <td>${student.class}</td>
            <td>${student.section}</td>
            <td>${student.email}</td>
            <td>${student.phone}</td>
            <td>
                <div class="action-buttons">
                    <button class="btn btn--secondary btn--action" onclick="editStudent(${student.id})">Edit</button>
                    <button class="btn btn--outline btn--action" onclick="deleteStudent(${student.id})">Delete</button>
                </div>
            </td>
        `;
        tbody.appendChild(row);
    });
}

function loadTeachersView() {
    const tbody = document.getElementById('teachersTableBody');
    if (!tbody) return;
    
    tbody.innerHTML = '';
    
    appData.teachers.forEach(teacher => {
        const row = document.createElement('tr');
        row.innerHTML = `
            <td>${teacher.name}</td>
            <td>${teacher.subject}</td>
            <td>${teacher.classes.join(', ')}</td>
            <td>${teacher.email}</td>
            <td>${teacher.phone}</td>
            <td>
                <div class="action-buttons">
                    <button class="btn btn--secondary btn--action" onclick="editTeacher(${teacher.id})">Edit</button>
                    <button class="btn btn--outline btn--action" onclick="deleteTeacher(${teacher.id})">Delete</button>
                </div>
            </td>
        `;
        tbody.appendChild(row);
    });
}

function loadAttendanceView() {
    // Populate class filter
    const classFilter = document.getElementById('classFilter');
    if (classFilter) {
        classFilter.innerHTML = '<option value="">All Classes</option>';
        
        appData.classes.forEach(cls => {
            const option = document.createElement('option');
            option.value = `${cls.name}${cls.section}`;
            option.textContent = `Class ${cls.name}${cls.section}`;
            classFilter.appendChild(option);
        });
    }
    
    // Set today's date
    const dateFilter = document.getElementById('dateFilter');
    if (dateFilter) {
        dateFilter.value = new Date().toISOString().split('T')[0];
    }
    
    filterAttendance();
}

function filterAttendance() {
    const classFilter = document.getElementById('classFilter');
    const dateFilter = document.getElementById('dateFilter');
    
    const classFilterValue = classFilter ? classFilter.value : '';
    const dateFilterValue = dateFilter ? dateFilter.value : '';
    
    let filteredAttendance = appData.attendance;
    
    if (classFilterValue) {
        filteredAttendance = filteredAttendance.filter(a => a.class === classFilterValue);
    }
    
    if (dateFilterValue) {
        filteredAttendance = filteredAttendance.filter(a => a.date === dateFilterValue);
    }
    
    const tbody = document.getElementById('attendanceTableBody');
    if (!tbody) return;
    
    tbody.innerHTML = '';
    
    filteredAttendance.forEach(record => {
        const student = appData.students.find(s => s.id === record.studentId);
        if (student) {
            const row = document.createElement('tr');
            row.innerHTML = `
                <td>${student.name}</td>
                <td>${record.class}</td>
                <td>${record.subject}</td>
                <td>${record.date}</td>
                <td>
                    <span class="status-badge status-badge--${record.status.toLowerCase()}">
                        ${record.status}
                    </span>
                </td>
            `;
            tbody.appendChild(row);
        }
    });
}

function loadTeacherDashboard() {
    if (!currentUser || !currentUser.teacherId) return;
    
    const teacher = appData.teachers.find(t => t.id === currentUser.teacherId);
    if (!teacher) return;
    
    // Calculate teacher stats
    const teacherClasses = teacher.classes;
    const teacherStudents = appData.students.filter(s => 
        teacherClasses.includes(`${s.class}${s.section}`)
    );
    
    const teacherStudentsEl = document.getElementById('teacherStudents');
    const teacherClassesEl = document.getElementById('teacherClasses');
    const teacherAttendanceEl = document.getElementById('teacherAttendance');
    
    if (teacherStudentsEl) teacherStudentsEl.textContent = teacherStudents.length;
    if (teacherClassesEl) teacherClassesEl.textContent = teacherClasses.length;
    
    // Calculate average attendance
    const teacherAttendance = appData.attendance.filter(a => a.subject === teacher.subject);
    const presentCount = teacherAttendance.filter(a => a.status === 'Present').length;
    const avgAttendance = teacherAttendance.length > 0 ? 
        Math.round((presentCount / teacherAttendance.length) * 100) : 0;
    
    if (teacherAttendanceEl) teacherAttendanceEl.textContent = `${avgAttendance}%`;
    
    // Load today's classes
    const classesList = document.getElementById('teacherClassesList');
    if (classesList) {
        classesList.innerHTML = '';
        
        teacherClasses.forEach(className => {
            const classDiv = document.createElement('div');
            classDiv.className = 'class-item';
            classDiv.innerHTML = `
                <div class="class-info">
                    <h5>Class ${className}</h5>
                    <p>${teacher.subject}</p>
                </div>
                <button class="btn btn--primary btn--sm" onclick="takeAttendanceForClass('${className}')">
                    Take Attendance
                </button>
            `;
            classesList.appendChild(classDiv);
        });
    }
}

function loadTakeAttendanceView() {
    if (!currentUser || !currentUser.teacherId) return;
    
    const teacher = appData.teachers.find(t => t.id === currentUser.teacherId);
    if (!teacher) return;
    
    // Populate class dropdown
    const classSelect = document.getElementById('attendanceClass');
    if (classSelect) {
        classSelect.innerHTML = '<option value="">Select Class</option>';
        
        teacher.classes.forEach(className => {
            const option = document.createElement('option');
            option.value = className;
            option.textContent = `Class ${className}`;
            classSelect.appendChild(option);
        });
    }
}

function loadStudentsForAttendance() {
    const selectedClassEl = document.getElementById('attendanceClass');
    const selectedDateEl = document.getElementById('attendanceDate');
    
    const selectedClass = selectedClassEl ? selectedClassEl.value : '';
    const selectedDate = selectedDateEl ? selectedDateEl.value : '';
    
    if (!selectedClass || !selectedDate) {
        alert('Please select both class and date');
        return;
    }
    
    const classStudents = appData.students.filter(s => 
        `${s.class}${s.section}` === selectedClass
    );
    
    const studentsList = document.getElementById('attendanceStudentsList');
    if (!studentsList) return;
    
    studentsList.innerHTML = '';
    
    classStudents.forEach(student => {
        // Check if attendance already exists
        const existingAttendance = appData.attendance.find(a => 
            a.studentId === student.id && a.date === selectedDate
        );
        
        const studentDiv = document.createElement('div');
        studentDiv.className = 'attendance-item';
        studentDiv.innerHTML = `
            <div class="student-info">
                <h5>${student.name}</h5>
                <p>Roll No: ${student.rollNo}</p>
            </div>
            <div class="radio-group">
                <div class="radio-item">
                    <input type="radio" id="present_${student.id}" name="attendance_${student.id}" value="Present" 
                           ${existingAttendance?.status === 'Present' ? 'checked' : ''}>
                    <label for="present_${student.id}">Present</label>
                </div>
                <div class="radio-item">
                    <input type="radio" id="absent_${student.id}" name="attendance_${student.id}" value="Absent"
                           ${existingAttendance?.status === 'Absent' ? 'checked' : ''}>
                    <label for="absent_${student.id}">Absent</label>
                </div>
            </div>
        `;
        studentsList.appendChild(studentDiv);
    });
    
    const saveBtn = document.getElementById('saveAttendanceBtn');
    if (saveBtn) {
        saveBtn.classList.remove('hidden');
    }
}

function saveAttendance() {
    const selectedClassEl = document.getElementById('attendanceClass');
    const selectedDateEl = document.getElementById('attendanceDate');
    
    const selectedClass = selectedClassEl ? selectedClassEl.value : '';
    const selectedDate = selectedDateEl ? selectedDateEl.value : '';
    
    if (!currentUser || !currentUser.teacherId) return;
    
    const teacher = appData.teachers.find(t => t.id === currentUser.teacherId);
    if (!teacher) return;
    
    const classStudents = appData.students.filter(s => 
        `${s.class}${s.section}` === selectedClass
    );
    
    classStudents.forEach(student => {
        const attendanceRadio = document.querySelector(`input[name="attendance_${student.id}"]:checked`);
        if (attendanceRadio) {
            // Remove existing attendance for this student and date
            appData.attendance = appData.attendance.filter(a => 
                !(a.studentId === student.id && a.date === selectedDate)
            );
            
            // Add new attendance record
            appData.attendance.push({
                studentId: student.id,
                date: selectedDate,
                status: attendanceRadio.value,
                subject: teacher.subject,
                class: selectedClass
            });
        }
    });
    
    saveToStorage();
    alert('Attendance saved successfully!');
    
    // Clear the form
    const studentsList = document.getElementById('attendanceStudentsList');
    if (studentsList) {
        studentsList.innerHTML = '';
    }
    
    const saveBtn = document.getElementById('saveAttendanceBtn');
    if (saveBtn) {
        saveBtn.classList.add('hidden');
    }
}

function loadStudentDashboard() {
    if (!currentUser || !currentUser.studentId) return;
    
    const student = appData.students.find(s => s.id === currentUser.studentId);
    if (!student) return;
    
    // Update profile info
    const studentNameEl = document.getElementById('studentName');
    const studentInfoEl = document.getElementById('studentInfo');
    
    if (studentNameEl) studentNameEl.textContent = student.name;
    if (studentInfoEl) {
        studentInfoEl.textContent = `Class ${student.class}${student.section} • Roll No: ${student.rollNo}`;
    }
    
    // Calculate attendance stats
    const studentAttendance = appData.attendance.filter(a => a.studentId === student.id);
    const presentDays = studentAttendance.filter(a => a.status === 'Present').length;
    const totalDays = studentAttendance.length;
    const overallPercentage = totalDays > 0 ? Math.round((presentDays / totalDays) * 100) : 0;
    
    const overallAttendanceEl = document.getElementById('studentOverallAttendance');
    const presentDaysEl = document.getElementById('studentPresentDays');
    const absentDaysEl = document.getElementById('studentAbsentDays');
    
    if (overallAttendanceEl) overallAttendanceEl.textContent = `${overallPercentage}%`;
    if (presentDaysEl) presentDaysEl.textContent = presentDays;
    if (absentDaysEl) absentDaysEl.textContent = totalDays - presentDays;
    
    // Load subject-wise attendance
    const subjectsList = document.getElementById('subjectAttendanceList');
    if (subjectsList) {
        subjectsList.innerHTML = '';
        
        const subjects = [...new Set(studentAttendance.map(a => a.subject))];
        
        subjects.forEach(subject => {
            const subjectAttendance = studentAttendance.filter(a => a.subject === subject);
            const subjectPresent = subjectAttendance.filter(a => a.status === 'Present').length;
            const subjectTotal = subjectAttendance.length;
            const subjectPercentage = subjectTotal > 0 ? Math.round((subjectPresent / subjectTotal) * 100) : 0;
            
            const subjectDiv = document.createElement('div');
            subjectDiv.className = 'subject-item';
            subjectDiv.innerHTML = `
                <div class="subject-info">
                    <h5>${subject}</h5>
                    <p>${subjectPresent}/${subjectTotal} classes attended</p>
                </div>
                <div class="attendance-percentage">
                    ${subjectPercentage}%
                </div>
            `;
            subjectsList.appendChild(subjectDiv);
        });
    }
}

function handleAddStudent(e) {
    e.preventDefault();
    
    const formData = new FormData(e.target);
    const newStudent = {
        id: Math.max(...appData.students.map(s => s.id), 0) + 1,
        name: formData.get('name'),
        email: formData.get('email'),
        class: formData.get('class'),
        section: formData.get('section'),
        phone: formData.get('phone'),
        rollNo: formData.get('rollNo')
    };
    
    appData.students.push(newStudent);
    saveToStorage();
    
    closeModals();
    loadStudentsView();
    
    alert('Student added successfully!');
}

function editStudent(id) {
    alert('Edit functionality would be implemented here');
}

function deleteStudent(id) {
    if (confirm('Are you sure you want to delete this student?')) {
        appData.students = appData.students.filter(s => s.id !== id);
        appData.attendance = appData.attendance.filter(a => a.studentId !== id);
        saveToStorage();
        loadStudentsView();
        alert('Student deleted successfully!');
    }
}

function editTeacher(id) {
    alert('Edit functionality would be implemented here');
}

function deleteTeacher(id) {
    if (confirm('Are you sure you want to delete this teacher?')) {
        appData.teachers = appData.teachers.filter(t => t.id !== id);
        saveToStorage();
        loadTeachersView();
        alert('Teacher deleted successfully!');
    }
}

function takeAttendanceForClass(className) {
    switchView('takeAttendanceView', 'takeAttendance', 'Take Attendance');
    
    setTimeout(() => {
        const classSelect = document.getElementById('attendanceClass');
        if (classSelect) {
            classSelect.value = className;
            loadStudentsForAttendance();
        }
    }, 100);
}

function closeModals() {
    document.querySelectorAll('.modal').forEach(modal => {
        modal.classList.add('hidden');
    });
}