import Navbar from "../components/Navbar";
import ChatBox from "../components/ChatBox";
import FeatureCard from "../components/FeatureCard";
import Footer from "../components/Footer";
import AboutSection from "../components/AboutSection";
import Testimonials from "../components/Testimonials";

function Home() {
  return (
    <>
      <Navbar />

      {/* Hero Section */}

      <section className="bg-gradient-to-r from-blue-700 via-blue-600 to-cyan-500 text-white">

        <div className="max-w-7xl mx-auto px-6 py-20">

          <div className="grid lg:grid-cols-2 gap-12 items-center">

            {/* Left Side */}

            <div>

              <span className="bg-white/20 px-4 py-2 rounded-full text-sm">
                🦷 AI Powered Dental Clinic
              </span>

              <h1 className="text-6xl font-extrabold leading-tight mt-6">
                Your Personal
                <br />
                AI Dental Assistant
              </h1>

              <p className="mt-6 text-xl text-blue-100 leading-8">
                Get instant answers about dental treatments,
                clinic timings, appointments, doctors,
                consultation fees and much more using our
                intelligent AI assistant powered by RAG and
                Gemini AI.
              </p>

              <div className="flex flex-wrap gap-4 mt-10">

                <button
                  className="bg-white text-blue-700 font-semibold px-8 py-4 rounded-xl shadow-lg hover:scale-105 transition"
                  onClick={() =>
                    document
                      .getElementById("chat")
                      ?.scrollIntoView({
                        behavior: "smooth",
                      })
                  }
                >
                  🤖 Start Chat
                </button>

                <button
                  className="border-2 border-white px-8 py-4 rounded-xl hover:bg-white hover:text-blue-700 transition"
                  onClick={() =>
                    document
                      .getElementById("chat")
                      ?.scrollIntoView({
                        behavior: "smooth",
                      })
                  }
                >
                  📅 Book Appointment
                </button>

              </div>

            </div>

            {/* Right Side */}

            <div id="chat">

              <ChatBox />

            </div>

          </div>

        </div>

      </section>

      {/* Features */}

      <section
        id="services"
        className="max-w-7xl mx-auto py-20 px-6"
      >

        <h2 className="text-4xl font-bold text-center mb-6">
          Why Choose Rashid Dental AI?
        </h2>

        <p className="text-center text-gray-600 max-w-3xl mx-auto mb-14">
          Experience fast, reliable and AI-powered assistance
          for appointments, treatments, clinic information,
          doctors and dental services.
        </p>

        <div className="grid md:grid-cols-2 lg:grid-cols-4 gap-8">

          <FeatureCard
            icon="📅"
            title="Book Appointment"
            text="Schedule appointments quickly through our AI assistant."
          />

          <FeatureCard
            icon="🤖"
            title="AI Assistant"
            text="Ask about doctors, treatments, clinic timings and fees."
          />

          <FeatureCard
            icon="🦷"
            title="Dental Services"
            text="Explore braces, implants, scaling, whitening, root canals and more."
          />

          <FeatureCard
            icon="💬"
            title="24/7 Support"
            text="Receive instant responses whenever you need dental information."
          />

        </div>

      </section>
      <AboutSection />

      <Testimonials />

      <Footer />

    </>
  );
}

export default Home;