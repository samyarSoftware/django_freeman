// Gallery
const thumbnails = document.querySelectorAll(
    '.product-gallery__thumbnail'
);

const mainImage = document.getElementById(
    'main-product-image'
);

thumbnails.forEach(thumbnail => {
    thumbnail.addEventListener('click', function () {

        mainImage.src = this.src;

        thumbnails.forEach(item => {
            item.classList.remove('active');
        });

        this.classList.add('active');
    });
});


// Like action

const likeBtn = document.querySelector('.product-info__like')
const url = likeBtn.getAttribute('data-url')
const csrfToken = likeBtn.getAttribute('data-csrf')

likeBtn.addEventListener('click', function(){
    fetch(url, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
            'X-CSRFToken': csrfToken,
        },
    })
    .then(response => response.json())
    .then(data => {
        if (data.liked) {
            this.setAttribute('fill', '#fff')
        }
        else {
            this.setAttribute('fill', '#e53935')
        }
    })
})

// Add cart

const addCartBtn = document.querySelector('.product-info__add-cart');
const addCartUrl = addCartBtn.getAttribute('data-url');
const djangoCsrfToken = addCartBtn.getAttribute('data-csrf')
const cartCount = document.querySelector('.header__cart-count');

addCartBtn.addEventListener('click', function(){
    fetch(addCartUrl, {
        method: 'POST',
        headers: {
            'Content-type': 'application/json',
            'X-CSRFToken': djangoCsrfToken
        }
    })
    .then(response => response.json())
    .then(data => {
        cartCount.innerHTML = data.cart_length;
    })
})
