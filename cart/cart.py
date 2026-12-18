from shop.models import Book


class Cart:
    def __init__(self, request):
        self.session = request.session
        cart = self.session.get('cart')
        if not cart:
            cart = self.session['cart'] = {}
        self.cart = cart

    def add_product(self, product):
        product_id = str(product.id)
        if product_id not in self.cart:
            self.cart[product_id] = {'quantity': 1, 'price': float(product.new_price)}
        self.save()

    def increase(self, product):
        product_id = str(product.id)
        self.cart[product_id]['quantity'] += 1
        self.save()

    def decrease(self, product):
        product_id = str(product.id)
        if self.cart[product_id]['quantity'] > 1: 
            self.cart[product_id]['quantity'] -= 1
            self.save()

    def remove(self, product):
        product_id = str(product.id)
        del self.cart[product_id]
        self.save()

    def clear(self):
        del self.session['cart']
        self.save()

    def get_total_price(self):
        total_price = sum(item['quantity'] * item['price'] for item in self.cart.values())
        return total_price

    def get_product_total_price(self, product):
        product_id = str(product.id)
        if product_id in self.cart:
            return self.cart[product_id]['quantity'] * self.cart[product_id]['price']
        return 0

    def __len__(self):
        return sum(item['quantity'] for item in self.cart.values())

    def __iter__(self):
        """
        Loop through cart items and fetch the products from the database
        """
        product_ids = self.cart.keys()
        products = Book.objects.filter(id__in=product_ids)
        copied_cart = self.cart.copy()
        for product in products:
            copied_cart[str(product.id)]['product'] = product
        for item in copied_cart.values():
            item['product_total_price'] = item['price'] * item['quantity']
            yield item

    def save(self):
        self.session.modified = True