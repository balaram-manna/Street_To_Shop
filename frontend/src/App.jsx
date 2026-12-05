
import Navbar from "./components/Navbar";
import Hero from "./components/Hero";
import VisualSearch from "./components/VisualSearch";
import Categories from "./components/Categories";
import About from "./components/About";
import Footer from "./components/Footer";
import BackendStatus from "./components/BackendStatus";

function App() {
  return (
    <div className="min-h-screen bg-white">
      <Navbar />

      <main>
        <section id="home">
          <Hero />
        </section>

        <section id="explore">
          <VisualSearch />
        </section>

        <Categories />
        <About />
      </main>

      <Footer />
      <BackendStatus />
    </div>
  );
}

export default App;
