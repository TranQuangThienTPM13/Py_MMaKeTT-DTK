# controller/order_controller.py
from flask import Blueprint, render_template, request, jsonify
from model.order import create_new_order, get_order_by_id

order_bp = Blueprint('order', __name__)

# --- VIEW ROUTES ---
@order_bp.route('/checkout')
def checkout_page():
    """MMK-98: Trang nhập thông tin thanh toán"""
    return render_template('checkout.html')

@order_bp.route('/order-success/<order_id>')
def order_success_page(order_id):
    """MMK-105: Trang thông báo thành công & theo dõi đơn"""
    # Truyền order_id vào html để JS gọi API lấy chi tiết
    return render_template('order_success.html', order_id=order_id)

# --- API ROUTES ---
@order_bp.route('/api/order/create', methods=['POST'])
def create_order_api():
    """MMK-97, MMK-102: Xử lý đặt hàng"""
    data = request.json
    # Validate cơ bản
    if not data.get('name') or not data.get('phone') or not data.get('address'):
        return jsonify({"success": False, "message": "Vui lòng điền đầy đủ thông tin giao hàng!"}), 400
    
    result = create_new_order(data)
    
    if result['success']:
        return jsonify(result)
    else:
        return jsonify(result), 400

@order_bp.route('/api/order/<order_id>', methods=['GET'])
def get_order_detail_api(order_id):
    """API lấy chi tiết đơn hàng"""
    order = get_order_by_id(order_id)
    if order:
        return jsonify(order)
    return jsonify({"error": "Order not found"}), 404