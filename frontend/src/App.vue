<template>
  <div class="container pt-3">
    <div class="h1 text-center border rounded bg-light p-2 mb-3">Journey Planner</div>
    <JourneyAccordion
      :journeys="journeys"
      :destinations="destinations"
      @refresh="fetchAll"
      @delete-journey="deleteJourney"
      @edit-journey="openJourneyModal"
      @add-destination="openDestinationModal"
      @edit-destination="openDestinationModal"
      @delete-destination="deleteDestination"
    />

    <button class="btn btn-primary mt-3" @click="openJourneyModal()">Add Journey</button>

    <JourneyModal
      v-if="showJourneyModal"
      :journey="currentJourney"
      @close="closeJourneyModal"
      @saved="handleJourneySaved"
      @updated="handleJourneyUpdated"
    />

    <DestinationModal
      v-if="showDestinationModal"
      :destination="currentDestination"
      :journeyId="currentJourneyId"
      @close="closeDestinationModal"
      @saved="fetchAll"
      @updated="fetchAll"
    />
  </div>
</template>

<script>
import JourneyAccordion from "./components/JourneyAccordion.vue";
import JourneyModal from "./components/JourneyModal.vue";
import DestinationModal from "./components/DestinationModal.vue";

export default {
  components: { JourneyAccordion, JourneyModal, DestinationModal },
  data() {
    return {
      journeys: [],
      destinations: [],
      showJourneyModal: false,
      currentJourney: null, // null means adding new
      showDestinationModal: false,
      currentDestination: null, // null means adding new
      currentJourneyId: null,
    };
  },
  mounted() {
    this.fetchAll();
  },
  methods: {
    async fetchAll() {
      const journeyRes = await fetch("http://10.6.52.48:8000/api/journeys/");
      this.journeys = await journeyRes.json();
      const destRes = await fetch("http://10.6.52.48:8000/api/destinations/");
      this.destinations = await destRes.json();
    },
    async deleteJourney(journey) {
      if (confirm(`Delete journey: ${journey.name}?`)) {
        await fetch(`http://10.6.52.48:8000/api/journeys/${journey.id}/`, { method: "DELETE" });
        this.fetchAll();
      }
    },
    openJourneyModal(journey = null) {
      this.currentJourney = journey ? { ...journey } : null;
      this.showJourneyModal = true;
    },
    closeJourneyModal() {
      this.showJourneyModal = false;
      this.currentJourney = null;
    },
    handleJourneySaved() {
      this.fetchAll();
      this.closeJourneyModal();
    },
    handleJourneyUpdated() {
      this.fetchAll();
      this.closeJourneyModal();
    },
    openDestinationModal(payload) {
      if (payload.destination) {
        this.currentDestination = { ...payload.destination };
      } else {
        this.currentDestination = null;
      }
      this.currentJourneyId = payload.journeyId || null;
      this.showDestinationModal = true;
    },
    closeDestinationModal() {
      this.showDestinationModal = false;
      this.currentDestination = null;
      this.currentJourneyId = null;
    },
    async deleteDestination(destination) {
      if (confirm(`Delete destination: ${destination.place}?`)) {
        await fetch(`http://10.6.52.48:8000/api/destinations/${destination.id}/`, { method: "DELETE" });
        this.fetchAll();
      }
    },
  },
};
</script>
