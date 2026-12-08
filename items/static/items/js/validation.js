// Form validation: no field should be left empty
document.addEventListener('DOMContentLoaded', function () {
    var form = document.getElementById('itemForm');
    if (!form) return;

    form.addEventListener('submit', function (event) {
        var valid = true;
        var fields = form.querySelectorAll('input[type="text"]');

        fields.forEach(function (field) {
            var error = document.getElementById(field.id + '_error');
            if (field.value.trim() === '') {
                valid = false;
                field.classList.add('invalid');
                error.style.display = 'block';
            } else {
                field.classList.remove('invalid');
                error.style.display = 'none';
            }
        });

        if (!valid) {
            event.preventDefault();
            alert('Please fill in all the fields. No field can be left empty.');
        }
    });
});
