# model/product.py

MOCK_PRODUCTS = [
    {
        "id": "SP001", 
        "name": "Bàn phím cơ Logitech G Pro X", 
        "vendor": "Logitech", 
        "price": 1500000, 
        "category": "Phụ kiện", 
        "views": 850, 
        "release_date": "2024-05-10",
        "status": "in_stock", 
        
        # --- EPIC 8: THÔNG TIN CHI TIẾT ---
        "description": "Bàn phím cơ gaming chuyên nghiệp, thiết kế TKL nhỏ gọn, switch có thể thay thế (Hot-swap). Led RGB LIGHTSYNC 16.8 triệu màu.",
        "attributes": [ # MMK-153
            {"name": "Kết nối", "value": "Dây USB tháo rời"},
            {"name": "Switch", "value": "GX Blue Clicky"},
            {"name": "Trọng lượng", "value": "900g"}
        ],
        "images": [ # MMK-155: Carousel ảnh
            "https://resource.logitechg.com/w_692,c_lpad,ar_4:3,q_auto,f_auto,dpr_1.0/d_transparent.gif/content/dam/gaming/en/products/pro-x-keyboard/pro-x-keyboard-gallery-1.png?v=1",
            "https://resource.logitechg.com/w_692,c_lpad,ar_4:3,q_auto,f_auto,dpr_1.0/d_transparent.gif/content/dam/gaming/en/products/pro-x-keyboard/pro-x-keyboard-gallery-2.png?v=1",
            "https://resource.logitechg.com/w_692,c_lpad,ar_4:3,q_auto,f_auto,dpr_1.0/d_transparent.gif/content/dam/gaming/en/products/pro-x-keyboard/pro-x-keyboard-gallery-3.png?v=1"
        ],
        "video": "https://www.youtube.com/embed/4H9F9H-Jc6c", # MMK-149: Video (Link Youtube Embed)
        
        "shop": { # MMK-150: Thông tin gian hàng
            "id": "S01",
            "name": "Logitech Official Store",
            "avatar": "https://i.pinimg.com/736x/2c/18/42/2c1842ea4001991d9c9a626573ae0712.jpg",
            "rating": 4.9
        },

        "reviews": [ # MMK-151, 160: Danh sách đánh giá
            {"user": "Minh Tuấn", "rating": 5, "comment": "Bàn phím gõ rất sướng, led đẹp!", "date": "2024-11-01"},
            {"user": "Hoàng Nam", "rating": 4, "comment": "Giao hàng hơi chậm nhưng hàng ngon.", "date": "2024-10-20"}
        ],
        "rating_avg": 4.5, # MMK-162

        "variants": [
            {"id": "v1", "name": "Đen - Red Switch", "stock": 10},
            {"id": "v2", "name": "Trắng - Blue Switch", "stock": 0}, 
        ]
    },
    {
        "id": "SP002", 
        "name": "Chuột không dây Razer Viper", 
        "vendor": "Razer", 
        "price": 800000, 
        "category": "Phụ kiện", 
        "views": 1200, 
        "release_date": "2024-06-01",
        "status": "in_stock",
        "description": "Chuột gaming siêu nhẹ, cảm biến quang học 20K DPI.",
        "images": ["https://assets3.razerzone.com/BgP4v_5yqM8wYw_5x6w_5x6w.png"], # Ảnh demo
        "video": "",
        "shop": {"id": "S02", "name": "Razer Store VN", "avatar": "https://upload.wikimedia.org/wikipedia/en/thumb/4/40/Razer_Inc._logo.svg/1200px-Razer_Inc._logo.svg.png", "rating": 4.8},
        "reviews": [],
        "rating_avg": 5.0,
        "variants": [
            {"id": "v3", "name": "Đen", "stock": 50},
            {"id": "v4", "name": "Hồng", "stock": 5}
        ]
    },
    # ... Các sản phẩm khác bạn có thể giữ nguyên hoặc thêm dữ liệu tương tự
]

def get_all_products():
    return MOCK_PRODUCTS

def get_product_by_id(pid):
    for p in MOCK_PRODUCTS:
        if p['id'] == pid:
            return p
    return None