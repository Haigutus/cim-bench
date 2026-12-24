#include <pybind11/pybind11.h>
#include <pybind11/stl.h>
#include <algorithm>
#include <functional>
#include <map>
#include <memory>
#include <stdexcept>
#include <string>
#include <type_traits>
#include <vector>

#include "IEC61970.hpp"
#include "CIMModel.hpp"
#include "CIMWriter.hpp"
#include "CGMESProfile.hpp"
#include "CimConstants.hpp"
#include "version.hpp"

namespace py = pybind11;

using Matcher = std::function<bool(BaseClass*)>;

template <class T>
bool is_a(BaseClass* object) {
    return dynamic_cast<T*>(object) != nullptr;
}

template <class T, class Member>
Matcher has(Member T::*member) {
    return [member](BaseClass* object) {
        auto* typed = dynamic_cast<T*>(object);
        if (!typed) return false;
        if constexpr (std::is_pointer_v<Member>) {
            return typed->*member != nullptr;
        } else {
            return (typed->*member).initialized;
        }
    };
}

static const std::map<std::string, Matcher> MATCHERS = {
    {"ACLineSegment", is_a<CIMPP::ACLineSegment>},
    {"SynchronousMachine", is_a<CIMPP::SynchronousMachine>},
    {"EnergyConsumer", is_a<CIMPP::EnergyConsumer>},  // and its subclasses
    {"Substation", is_a<CIMPP::Substation>},
    {"ACLineSegment.r", has(&CIMPP::ACLineSegment::r)},
    {"EnergyConsumer.p", has(&CIMPP::EnergyConsumer::p)},
    {"SvVoltage.v", has(&CIMPP::SvVoltage::v)},
    {"Terminal.TopologicalNode", has(&CIMPP::Terminal::TopologicalNode)},
    {"BaseVoltage.nominalVoltage", has(&CIMPP::BaseVoltage::nominalVoltage)},
};

class LibCIMppBenchmark {
private:
    std::unique_ptr<CIMModel> model;

public:
    LibCIMppBenchmark() : model(std::make_unique<CIMModel>()) {}

    static const std::string& get_release_version() {
        static const std::string release_version(RELEASE_VERSION);
        return release_version;
    }

    static const std::string& get_cim_version() {
        static const std::string cim_version(CimVersion);
        return cim_version;
    }

    void load(const std::vector<std::string>& file_paths) {
        // Disable dependency checking for parsing
        model->setDependencyCheckOff();

        for (const auto& path : file_paths) {
            if (!model->addCIMFile(path)) {
                throw std::runtime_error("File not found or not XML: " + path);
            }
        }
        model->parseFiles();
    }

    // Number of objects of a class ("Substation"), or of objects that have a
    // property ("SvVoltage.v"). An unknown name throws std::out_of_range.
    size_t count(const std::string& name) {
        const auto& matches = MATCHERS.at(name);
        return std::count_if(model->Objects.begin(), model->Objects.end(), matches);
    }

    std::map<std::string, std::string> write(const std::string& output_path) {
        auto classProfileMap = CIMWriter::getClassProfileMap(model->Objects);
        std::map<CGMESProfile, std::string> profileFileMap = CIMWriter::writeFiles(output_path, model->Objects, "libcimpp", classProfileMap);
        std::map<std::string, std::string> resultMap;
        for (const auto& profileAndFile : profileFileMap) {
            resultMap.emplace(getProfileShortName(profileAndFile.first), profileAndFile.second);
        }
        return resultMap;
    }
};

PYBIND11_MODULE(_libcimpp_benchmark, m) {
    m.doc() = "libcimpp benchmark wrapper for Python";

    py::class_<LibCIMppBenchmark>(m, "LibCIMppBenchmark")
        .def(py::init<>())
        .def("load", &LibCIMppBenchmark::load,
             py::arg("file_paths"),
             "Load CIM files from the given paths")
        .def_static("get_release_version", &LibCIMppBenchmark::get_release_version,
             "Get Release Version")
        .def_static("get_cim_version", &LibCIMppBenchmark::get_cim_version,
             "Get CIM Version")
        .def("count", &LibCIMppBenchmark::count,
             py::arg("name"),
             "Count the objects of a class, or the objects that have a property")
        .def("write", &LibCIMppBenchmark::write,
             py::arg("output_path"),
             "Write the CIM data to RDF/XML files separated by profiles. Returns written files as mapping of profile to file");
}
