import datetime
import random
from model.cart import get_cart_details, clear_cart
# CẬP NHẬT: Import hàm gửi thông báo (Epic 6)
from model.notification import add_notification, add_seller_notification



# Giả lập Database chứa đơn hàng
MOCK_ORDERS = []

def create_new_order(customer_data):
    """
    MMK-97, MMK-107: Tạo đơn hàng mới từ giỏ hàng hiện tại
    customer_data gồm: tên, sdt, địa chỉ, phương thức thanh toán
    """
    # 1. Lấy dữ liệu từ giỏ hàng hiện tại
    cart_info = get_cart_details()
    if not cart_info['items']:
        return {"success": False, "message": "Giỏ hàng trống!"}

    # 2. Tạo mã đơn hàng ngẫu nhiên (Ví dụ: ORD-12345)
    order_id = f"ORD-{random.randint(10000, 99999)}"

    # 3. Tạo object đơn hàng
    new_order = {
        "id": order_id,
        "customer": {
            "name": customer_data.get('name'),
            "phone": customer_data.get('phone'),
            "address": customer_data.get('address'),
        },
        "items": cart_info['items'], # Lưu lại danh sách sp tại thời điểm mua
        "financials": {
            "subtotal": cart_info['subtotal'],
            "shipping_fee": cart_info['shipping_fee'],
            "discount": cart_info['discount'],
            "total": cart_info['final_total']
        },
        "payment_method": customer_data.get('payment_method'), # MMK-100
        "status": "pending", # pending, paid, shipped
        "created_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    # MMK-104: Giả lập xử lý thanh toán Online
    if new_order['payment_method'] == 'banking':
        # Ở thực tế sẽ gọi API ngân hàng ở đây
        new_order['status'] = 'paid' # Giả sử đã thanh toán thành công

    # 4. Lưu vào "Database"
    MOCK_ORDERS.append(new_order)

    # 5. Xóa giỏ hàng cũ đi
    clear_cart()

    # --- THÔNG BÁO (EPIC 6 & 7) ---
    
    # 1. Báo cho Người Mua (Epic 6)
    add_notification(
        title="📦 Đặt hàng thành công!",
        message=f"Đơn hàng {order_id} của bạn đang được xử lý.",
        noti_type="order"
    )

    # 2. Báo cho Người Bán (Epic 7 - MMK-140, 141)
    add_seller_notification(
        title="💰 Có đơn hàng mới!",
        message=f"Khách {new_order['customer']['name']} vừa đặt đơn {order_id}. Tổng tiền: {new_order['financials']['total']:,} đ",
        noti_type="order"
    )
    # ------------------------------

    print(f"DEBUG: Đã tạo đơn {order_id}")
    return {"success": True, "message": "Đặt hàng thành công!", "order_id": order_id}

def get_order_by_id(order_id):
    for order in MOCK_ORDERS:
        if order['id'] == order_id:
            return order
    return None