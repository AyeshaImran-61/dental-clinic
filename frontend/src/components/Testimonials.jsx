function Testimonials() {

  const reviews = [
    {
      name: "Ayesha",
      text: "Very easy appointment booking and fast AI responses."
    },
    {
      name: "Ali",
      text: "Beautiful interface and helpful dental information."
    },
    {
      name: "Sara",
      text: "Professional clinic experience with AI assistance."
    }
  ];

  return (

    <section className="bg-gray-100 py-20">

      <div className="max-w-7xl mx-auto px-6">

        <h2 className="text-4xl font-bold text-center mb-12">
          Patient Reviews
        </h2>

        <div className="grid md:grid-cols-3 gap-8">

          {reviews.map((item, index) => (

            <div
              key={index}
              className="bg-white rounded-3xl shadow-lg p-8"
            >

              <div className="text-yellow-400 text-2xl">
                ⭐⭐⭐⭐⭐
              </div>

              <p className="mt-4 text-gray-600">
                {item.text}
              </p>

              <h3 className="font-bold mt-6">
                {item.name}
              </h3>

            </div>

          ))}

        </div>

      </div>

    </section>

  );
}

export default Testimonials;