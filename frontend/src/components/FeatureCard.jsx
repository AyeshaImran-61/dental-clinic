function FeatureCard({ icon, title, text }) {
  return (
    <div className="group bg-white rounded-3xl p-8 shadow-lg hover:shadow-2xl hover:-translate-y-3 transition-all duration-300 border border-gray-100">

      <div className="w-20 h-20 rounded-2xl bg-gradient-to-r from-blue-600 to-cyan-500 flex items-center justify-center text-4xl mb-6 group-hover:scale-110 transition">

        {icon}

      </div>

      <h3 className="text-2xl font-bold text-gray-800 mb-4">

        {title}

      </h3>

      <p className="text-gray-600 leading-7">

        {text}

      </p>

      <button className="mt-6 text-blue-600 font-semibold hover:translate-x-2 transition">

        Learn More →

      </button>

    </div>
  );
}

export default FeatureCard;