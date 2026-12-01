from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name="Tên danh mục")
    slug = models.SlugField(unique=True)

    def __str__(self):
        return self.name

class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products', verbose_name="Danh mục")
    name = models.CharField(max_length=200, verbose_name="Tên bó hoa / quà")
    price = models.IntegerField(verbose_name="Giá bán (VNĐ)")
    image = models.ImageField(upload_to='products/', blank=True, null=True, verbose_name="Hình ảnh")
    description = models.TextField(blank=True, verbose_name="Mô tả chi tiết")
    is_available = models.BooleanField(default=True, verbose_name="Còn nhận đơn")
    created_at = models.DateTimeField(auto_now_add=True)

class Order(models.Model):
        TIME_SLOTS = [
            ('morning', 'Sáng (8h00 - 11h00)'),
            ('afternoon', 'Chiều (14h00 - 17h00)'),
            ('evening', 'Tối (18h00 - 21h00)'),
        ]
        STATUS_CHOICES = [
            ('new', 'Đơn mới'),
            ('preparing', 'Đang cắm hoa'),
            ('delivering', 'Đang giao'),
            ('done', 'Đã giao xong'),
            ('cancelled', 'Đã hủy'),
        ]

        product = models.ForeignKey(Product, on_delete=models.SET_NULL, null=True, verbose_name="Sản phẩm đặt")
        quantity = models.PositiveIntegerField(default=1, verbose_name="Số lượng")
        total_price = models.IntegerField(verbose_name="Tổng tiền (VNĐ)")
        
        sender_name = models.CharField(max_length=100, verbose_name="Tên người đặt")
        sender_phone = models.CharField(max_length=20, verbose_name="SĐT người đặt")
        
        recipient_name = models.CharField(max_length=100, verbose_name="Tên người nhận")
        recipient_phone = models.CharField(max_length=20, verbose_name="SĐT người nhận")
        shipping_address = models.TextField(verbose_name="Địa chỉ giao hoa")
        
        delivery_date = models.DateField(verbose_name="Ngày giao")
        delivery_time_slot = models.CharField(max_length=20, choices=TIME_SLOTS, default='morning', verbose_name="Khung giờ giao")
        card_message = models.TextField(blank=True, verbose_name="Nội dung ghi thiệp / banner")
        
        status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new', verbose_name="Trạng thái đơn")
        created_at = models.DateTimeField(auto_now_add=True, verbose_name="Thời gian đặt")

        def __str__(self):
            return f"Đơn #{self.id} - {self.sender_name} ({self.get_status_display()})"

        def __str__(self):
            return self.name
