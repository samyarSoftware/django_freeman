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