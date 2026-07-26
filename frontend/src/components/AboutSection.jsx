function AboutSection() {
  return (
    <section className="bg-white py-20">

      <div className="max-w-7xl mx-auto px-6 grid lg:grid-cols-2 gap-12 items-center">

        <div>

          <img
            src="https://images.unsplash.com/photo-1588776814546-1ffcf47267a5?w=900"
            alt="Dental Clinic"
            className="rounded-3xl shadow-2xl"
          />

        </div>

        <div>

          <span className="text-blue-600 font-semibold">
            ABOUT OUR CLINIC
          </span>

          <h2 className="text-5xl font-bold mt-3">
            Modern Dentistry
            <br />
            Powered by AI
          </h2>

          <p className="mt-6 text-gray-600 leading-8">
            Rashid Dental AI combines modern dental care with
            artificial intelligence to help patients quickly
            obtain clinic information, book appointments and
            learn about dental procedures anytime.
          </p>

          <div className="grid grid-cols-2 gap-6 mt-8">

            <div className="bg-blue-50 p-5 rounded-2xl">
              <h3 className="text-4xl font-bold text-blue-600">
                24/7
              </h3>

              <p>AI Assistance</p>
            </div>

            <div className="bg-blue-50 p-5 rounded-2xl">
              <h3 className="text-4xl font-bold text-blue-600">
                100%
              </h3>

              <p>Secure Chat</p>
            </div>

          </div>

        </div>

      </div>

    </section>
  );
}

export default AboutSection;