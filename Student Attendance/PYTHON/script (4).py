# Create sample login page in PHP
php_login = '''<?php
/**
 * Login Page
 * Student Attendance Management System
 */

require_once 'config.php';

// Redirect if already logged in
if (SessionManager::isLoggedIn()) {
    $role = SessionManager::get('role');
    header('Location: ' . BASE_URL . $role . '/dashboard.php');
    exit();
}
?>

<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Login - <?php echo APP_NAME; ?></title>
    <link rel="stylesheet" href="assets/css/style.css">
    <link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css" rel="stylesheet">
</head>
<body class="login-body">
    <div class="login-container">
        <div class="login-card">
            <div class="login-header">
                <i class="fas fa-graduation-cap"></i>
                <h1><?php echo APP_NAME; ?></h1>
                <p>Welcome back! Please sign in to your account</p>
            </div>
            
            <div class="alert alert-error" id="errorAlert" style="display: none;"></div>
            <div class="alert alert-success" id="successAlert" style="display: none;"></div>
            
            <form id="loginForm" class="login-form">
                <div class="form-group">
                    <label class="form-label">
                        <i class="fas fa-users"></i>
                        User Type
                    </label>
                    <select id="userType" class="form-control" required>
                        <option value="">Select User Type</option>
                        <option value="admin">Administrator</option>
                        <option value="teacher">Teacher</option>
                        <option value="student">Student</option>
                    </select>
                </div>
                
                <div class="form-group">
                    <label class="form-label">
                        <i class="fas fa-user"></i>
                        Username
                    </label>
                    <input type="text" id="username" class="form-control" required>
                </div>
                
                <div class="form-group">
                    <label class="form-label">
                        <i class="fas fa-lock"></i>
                        Password
                    </label>
                    <input type="password" id="password" class="form-control" required>
                </div>
                
                <button type="submit" class="btn btn-primary btn-block" id="loginBtn">
                    <span id="loginBtnText">Sign In</span>
                    <i class="fas fa-spinner fa-spin" id="loginBtnSpinner" style="display: none;"></i>
                </button>
            </form>
            
            <div class="demo-credentials">
                <h4>Demo Credentials:</h4>
                <div class="credentials-grid">
                    <div class="credential-item">
                        <strong>Admin:</strong><br>
                        Username: admin<br>
                        Password: admin123
                    </div>
                    <div class="credential-item">
                        <strong>Teacher:</strong><br>
                        Username: teacher1<br>
                        Password: teacher123
                    </div>
                    <div class="credential-item">
                        <strong>Student:</strong><br>
                        Username: student1<br>
                        Password: student123
                    </div>
                </div>
            </div>
        </div>
    </div>

    <script src="https://code.jquery.com/jquery-3.6.0.min.js"></script>
    <script>
        $(document).ready(function() {
            $('#loginForm').on('submit', function(e) {
                e.preventDefault();
                
                const formData = {
                    action: 'login',
                    username: $('#username').val(),
                    password: $('#password').val(),
                    role: $('#userType').val()
                };
                
                // Show loading
                $('#loginBtn').prop('disabled', true);
                $('#loginBtnText').text('Signing In...');
                $('#loginBtnSpinner').show();
                $('#errorAlert, #successAlert').hide();
                
                $.ajax({
                    url: 'auth.php',
                    type: 'POST',
                    contentType: 'application/json',
                    data: JSON.stringify(formData),
                    success: function(response) {
                        if (response.status === 'success') {
                            $('#successAlert').text(response.message).show();
                            setTimeout(function() {
                                window.location.href = response.data.redirect;
                            }, 1000);
                        } else {
                            $('#errorAlert').text(response.message).show();
                        }
                    },
                    error: function() {
                        $('#errorAlert').text('An error occurred. Please try again.').show();
                    },
                    complete: function() {
                        $('#loginBtn').prop('disabled', false);
                        $('#loginBtnText').text('Sign In');
                        $('#loginBtnSpinner').hide();
                    }
                });
            });
            
            // Quick login for demo
            $('.credential-item').on('click', function() {
                const text = $(this).text();
                if (text.includes('admin')) {
                    $('#userType').val('admin');
                    $('#username').val('admin');
                    $('#password').val('admin123');
                } else if (text.includes('Teacher')) {
                    $('#userType').val('teacher');
                    $('#username').val('teacher1');
                    $('#password').val('teacher123');
                } else if (text.includes('Student')) {
                    $('#userType').val('student');
                    $('#username').val('student1');
                    $('#password').val('student123');
                }
            });
        });
    </script>
</body>
</html>'''

# Save the login page
with open('login.php', 'w') as f:
    f.write(php_login)

print("PHP login page created successfully!")
print("File saved as: login.php")