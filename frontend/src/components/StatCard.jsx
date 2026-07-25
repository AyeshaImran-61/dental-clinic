function StatCard({ title, value, color }) {
  return (
    <div className="bg-white rounded-3xl shadow-lg p-6 hover:shadow-2xl hover:-translate-y-2 transition-all duration-300">

      <p className="text-gray-500 text-lg">
        {title}
      </p>

      <h2 className={`text-5xl font-bold mt-3 ${color}`}>
        {value}
      </h2>

    </div>
  );
}

export default StatCard;