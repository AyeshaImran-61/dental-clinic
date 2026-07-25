function Footer() {
  return (
    <footer className="bg-slate-900 text-white mt-20">

      <div className="max-w-7xl mx-auto px-6 py-16">

        <div className="grid md:grid-cols-3 gap-10">

          <div>

            <h2 className="text-3xl font-bold mb-4">

              🦷 Rashid Dental AI

            </h2>

            <p className="text-gray-400 leading-7">

              AI-powered dental assistant helping patients
              book appointments, explore treatments and
              receive instant answers 24/7.

            </p>

          </div>

          <div>

            <h3 className="text-xl font-semibold mb-4">

              Technologies

            </h3>

            <ul className="space-y-2 text-gray-400">

              <li>⚛ React</li>
              <li>⚡ FastAPI</li>
              <li>🤖 Gemini AI</li>
              <li>📚 RAG</li>
              <li>🐘 PostgreSQL</li>

            </ul>

          </div>

          <div>

            <h3 className="text-xl font-semibold mb-4">

              Contact

            </h3>

            <p className="text-gray-400">

              📞 0300-7681441

            </p>

            <p className="text-gray-400 mt-2">

              📧 info@rashiddental.com

            </p>

            <p className="text-gray-400 mt-2">

              📍 Rashid Dental Clinic

            </p>

          </div>

        </div>

        <hr className="border-gray-700 my-10" />

        <p className="text-center text-gray-500">

          © 2026 Rashid Dental Clinic. All Rights Reserved.

        </p>

      </div>

    </footer>
  );
}

export default Footer;