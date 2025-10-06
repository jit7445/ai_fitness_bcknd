// BMI = weight(kg) / height(m)^2
function calculateBMI(weight, height) {
    return Math.round(weight / ((height / 100) ** 2) * 100) / 100;
}

function calculateTDEE(weight, height, age, gender, activityLevel) {
    let bmr;
    if (gender.toLowerCase() === "male") {
        bmr = 10 * weight + 6.25 * height - 5 * age + 5;
    } else {
        bmr = 10 * weight + 6.25 * height - 5 * age - 161;
    }

    const activityFactors = {
        sedentary: 1.2,
        light: 1.375,
        moderate: 1.55,
        active: 1.725,
        very_active: 1.9
    };

    return Math.round(bmr * (activityFactors[activityLevel] || 1.2) * 100) / 100;
}

export default { calculateBMI, calculateTDEE };