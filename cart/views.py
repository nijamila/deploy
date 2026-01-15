from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .models import Cart, CartItem
from products.models import Product

class CartView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        cart, _ = Cart.objects.get_or_create(user=request.user)
        data = [
            {"product": item.product.name, "quantity": item.quantity}
            for item in cart.items.all()
        ]
        return Response(data)

    def post(self, request):
        cart, _ = Cart.objects.get_or_create(user=request.user)
        product = Product.objects.get(id=request.data['product_id'])
        item, _ = CartItem.objects.get_or_create(cart=cart, product=product)
        item.quantity += 1
        item.save()
        return Response({"detail": "Added to cart"})

    def delete(self, request):
        CartItem.objects.filter(cart__user=request.user).delete()
        return Response({"detail": "Cart cleared"})
