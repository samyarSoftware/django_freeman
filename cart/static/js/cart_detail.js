// Update Quantity

let plusBtns = document.querySelectorAll('.quantity-control__plus')
let minusBtns = document.querySelectorAll('.quantity-control__minus')
let url = document.querySelector('.cart-item').getAttribute('data-url')
let csrfToken = document.querySelector('.cart-item').getAttribute('data-csrf')
const totalPrice = document.querySelector('#cart-total')
let totalItemsCount = document.querySelector('#cart-count');

minusBtns.forEach(minusBtn => {
    minusBtn.addEventListener('click', function(){
    let productId = this.closest('.cart-item').getAttribute('data-product-id');
    let currentNumber = this.closest('.cart-item').querySelector('.quantity-control__input');
    let productTotalPrice = this.closest('.cart-item').querySelector('.cart-item__total-value');
    updateQuantity('decrease', productId, currentNumber, productTotalPrice)
    })
    window.currentNumber = minusBtn.closest('.quantity-control__input');
})

plusBtns.forEach(plusBtn => {
    plusBtn.addEventListener('click', function(){
    let productId = this.closest('.cart-item').getAttribute('data-product-id');
    let currentNumber = this.closest('.cart-item').querySelector('.quantity-control__input');
    let productTotalPrice = this.closest('.cart-item').querySelector('.cart-item__total-value')
    updateQuantity('increase', productId, currentNumber, productTotalPrice)
    })
})

function updateQuantity(action, productId, currentNumber, productTotalPrice){
    fetch(url, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
            'X-CSRFToken': csrfToken,
        },
        body: JSON.stringify({
            product_id: productId,
            action: action,
        })
    })
    .then(response => response.json())
    .then(data => {
        document.querySelector('.header__cart-count').innerHTML = data.cart_length;
        currentNumber.value = data.product_count;
        totalPrice.innerHTML = data.total_price;
        productTotalPrice.innerHTML = data.product_total_price;
        totalItemsCount.innerHTML = data.cart_length;

    })
}


// Remove Product

const removeBtns = document.querySelectorAll('.cart-item__remove');

removeBtns.forEach(removeBtn => {
    removeBtn.addEventListener('click', function(){
        fetch(removeBtn.getAttribute('data-url'), {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'X-CSRFToken': removeBtn.getAttribute('data-csrf'),
            },
        })
        .then(response => response.json())
        .then(data => {
            removeBtn.closest('.cart-item').remove();
            document.querySelector('.header__cart-count').innerHTML = data.cart_length;
            totalPrice.innerHTML = data.total_price;
            totalItemsCount.innerHTML = data.cart_length;
        })
    })
})