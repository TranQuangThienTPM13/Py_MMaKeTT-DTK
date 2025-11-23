from flask import Flask

# Import các controller của cả 3 Epic
from controller.home_controller import home_bp   # Epic 1: Trang chủ & Tìm kiếm
from controller.shop_controller import shop_bp   # Epic 2: Kênh người bán & Admin
from controller.cart_controller import cart_bp   # Epic 3: Giỏ hàng & Thanh toán
from controller.order_controller import order_bp # <--- THÊM DÒNG NÀY
from controller.notification_controller import noti_bp 
from controller.user_client_controller import user_bp

app = Flask(__name__)

# Load cấu hình từ config.py
try:
    app.config.from_pyfile('config.py')
except FileNotFoundError:
    # Cấu hình mặc định phòng hờ nếu quên tạo file config.py
    app.config['SECRET_KEY'] = 'dev_key_123'
    print("⚠️ Cảnh báo: Không tìm thấy file config.py, đang dùng cấu hình mặc định.")

# --- ĐĂNG KÝ CÁC BLUEPRINTS (ROUTES) ---
# 1. Route cho Trang chủ, Tìm kiếm
app.register_blueprint(home_bp)

# 2. Route cho Kênh người bán, Admin
app.register_blueprint(shop_bp)

# 3. Route cho Giỏ hàng (Phải có dòng này mới vào được /cart)
app.register_blueprint(cart_bp)

app.register_blueprint(order_bp) # <--- THÊM DÒNG NÀY

app.register_blueprint(noti_bp)

app.register_blueprint(user_bp)

if __name__ == '__main__':
    # Chạy server với chế độ debug để tự reload khi sửa code
    print("🚀 Server đang chạy tại: http://127.0.0.1:5000/")
    app.run(debug=True)

    